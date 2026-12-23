#!/usr/bin/env python3
"""Estimates how much of the 5-hour usage limit is gone, for an agent that
cannot see the real meter (a cloud session). It adds up the tokens Claude Code
records in this session's transcript, weighted roughly by price, and scales
them by the last real reading somebody gave it.

    python3 tools/window.py                      one line: used %, phase, times
    python3 tools/window.py --set 29 05:40       real reading now: 29% used, resets 05:40 UTC
    python3 tools/window.py --set 29 05:40 01:36     the same, read at 01:36 UTC
    python3 tools/window.py --wait               sleep until 3 minutes after the reset (run in background)

Another transcript folder: WKC2_TRANSCRIPTS=<dir>. What to do in each phase:
AGENTS.md, "The 5-hour limit". It is an estimate: other sessions on the account
use the same limit, and the exact formula is not published.
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / 'build' / 'window.json'
HOURS5 = timedelta(hours=5)
PHASES = ((90, 'PAUSE'), (86, 'CHECKPOINT'), (80, 'LANDING'), (0, 'WORK'))


def transcripts():
    if 'WKC2_TRANSCRIPTS' in os.environ:
        return Path(os.environ['WKC2_TRANSCRIPTS'])
    return Path.home() / '.claude' / 'projects' / re.sub(r'[^A-Za-z0-9]', '-', str(ROOT))


def requests(since):
    """[(time, cost)] of every request after since, each counted once."""
    seen = {}
    for path in transcripts().rglob('*.jsonl'):
        if path.stat().st_mtime < since.timestamp():
            continue
        with open(path, encoding='utf-8', errors='replace') as f:
            for line in f:
                if '"usage"' not in line or '"assistant"' not in line:
                    continue
                try:
                    e = json.loads(line)
                    u, at = e['message']['usage'], datetime.fromisoformat(e['timestamp'].replace('Z', '+00:00'))
                except (ValueError, KeyError, TypeError):
                    continue
                if at < since:
                    continue
                write = u.get('cache_creation_input_tokens') or 0
                hour = (u.get('cache_creation') or {}).get('ephemeral_1h_input_tokens') or 0
                cost = ((u.get('input_tokens') or 0) + 1.25 * (write - hour) + 2 * hour
                        + 0.1 * (u.get('cache_read_input_tokens') or 0) + 5 * (u.get('output_tokens') or 0))
                key = e['message'].get('id') or e.get('uuid')
                first, most = seen.get(key, (at, 0))
                seen[key] = (min(first, at), max(most, cost))
    return sorted(seen.values())


def clock(text, near, after):
    """HH:MM (UTC) as the closest such time after (or before) near."""
    h, m = map(int, text.split(':'))
    t = near.replace(hour=h, minute=m, second=0, microsecond=0)
    if after and t <= near:
        t += timedelta(days=1)
    if not after and t > near:
        t -= timedelta(days=1)
    return t


def main():
    now = datetime.now(timezone.utc)
    args = sys.argv[1:]
    if args[:1] == ['--set']:
        percent = float(args[1])
        at = clock(args[3], now, False) if len(args) > 3 else now
        reset = clock(args[2], at, True)
        cost = sum(c for t, c in requests(reset - HOURS5) if t <= at)
        if not cost or not percent:
            sys.exit('window.py: no recorded usage in that window to scale by')
        STATE.parent.mkdir(exist_ok=True)
        STATE.write_text(json.dumps({'reset': reset.isoformat(), 'per_percent': cost / percent}) + '\n')
    if not STATE.exists():
        sys.exit('window.py: no reading yet; use --set PERCENT RESET (UTC), or ask the coordinator')
    state = json.loads(STATE.read_text())
    reset = datetime.fromisoformat(state['reset'])
    # Past the reset, a new window starts with the first request after it, on a ten-minute mark.
    log = requests(reset - HOURS5)
    while reset <= now:
        later = [t for t, _ in log if t >= reset]
        start = later[0] if later else now
        start = max(reset, start.replace(minute=start.minute // 10 * 10, second=0, microsecond=0))
        reset = start + HOURS5
    if args[:1] == ['--wait']:
        wake = reset + timedelta(minutes=3)
        print(f'waiting until {wake:%H:%M} UTC', flush=True)
        while datetime.now(timezone.utc) < wake:
            time.sleep(30)
        print('the 5-hour limit has reset: resume work')
        return
    start = reset - HOURS5
    used = sum(c for t, c in log if t >= start) / state['per_percent']
    phase = next(name for least, name in PHASES if used >= least)
    recent = sum(c for t, c in log if t >= max(start, now - timedelta(minutes=30))) / state['per_percent']
    span = max(1, min(30, (now - start).total_seconds() / 60))
    end = now + timedelta(minutes=(90 - used) * span / recent) if recent else reset
    pace = f'90% at about {end:%H:%M}' if used < 90 and end < reset else 'no pause before the reset' if used < 90 else 'over 90%'
    print(f'{phase}: about {used:.0f}% of the 5-hour limit used, {pace}, resets {reset:%H:%M} UTC')


if __name__ == '__main__':
    main()
