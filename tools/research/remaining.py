"""What is left to match, by area and by how close the lifted code gets.

    python3 tools/research/remaining.py [ADDRS_OUT MAX_BYTES MIN% MAX%]

Reads progress/report.json (matched) and build/check_unpruned.log (how close;
from tools/research/unpruned.sh). With arguments, also writes the unmatched
functions of up to MAX_BYTES bytes whose lifted code scores MIN% to MAX% to
ADDRS_OUT, one hex address per line, for WKC2_PERM_ADDRS or find_shape.py."""
import collections
import json
import re
import sys
sys.path.insert(0, 'tools')
from common import load_functions

BANDS = ('80+', '60-80', '40-60', '<40', 'no lift')
SIZES = ((64, '<=64'), (128, '<=128'), (256, '<=256'), (512, '<=512'), (1 << 30, '>512'))


def main():
    functions = load_functions()
    report = json.load(open('progress/report.json', encoding='utf-8'))
    done = {int(f['metadata']['virtualAddress']) for u in report['units'] for f in u.get('functions', [])
            if f.get('fuzzyMatchPercent', 0) >= 100}
    log = open('build/check_unpruned.log', encoding='utf-8', errors='replace').read()
    fuzzy = {int(a, 16): float(p) for a, p in re.findall(r'^([0-9a-f]{8}) +([\d.]+)%', log, re.M)}

    def band(a):
        p = fuzzy.get(a)
        return 'no lift' if p is None else '80+' if p >= 80 else '60-80' if p >= 60 else '40-60' if p >= 40 else '<40'
    print(f'{len(done)} of {len(functions)} match')
    for name, lo, hi in (('game', 0, 0xbd0000), ('havok/lib', 0xbd0000, 1 << 32)):
        n, size, by_size = collections.Counter(), collections.Counter(), collections.Counter()
        for a, s in functions.items():
            if lo <= a < hi and a not in done:
                n[band(a)] += 1
                size[band(a)] += s
                by_size[next(t for limit, t in SIZES if s <= limit)] += 1
        print(f'{name:10}' + '  '.join(f'{b}: {n[b]} ({size[b] // 1024} KB)' for b in BANDS))
        print(' ' * 10 + '  '.join(f'{t} bytes: {by_size[t]}' for _, t in SIZES))
    if len(sys.argv) > 4:
        limit, low, high = int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
        rows = [a for a in sorted(functions) if a not in done and functions[a] <= limit
                and low <= fuzzy.get(a, -1) <= high]
        with open(sys.argv[1], 'w', newline='\n') as f:
            f.writelines(f'{a:08x}\n' for a in rows)
        print(f'{len(rows)} addresses in {sys.argv[1]}')


if __name__ == '__main__':
    main()
