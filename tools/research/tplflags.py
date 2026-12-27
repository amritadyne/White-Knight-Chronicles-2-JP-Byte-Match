#!/usr/bin/env python3
"""Try compiler flags on hand-written templates that don't match yet (tpl.py's
format), and give the ones that come out exact their `// flags:` line.

    python3 tools/research/tplflags.py build/try/ti/*.cpp
    python3 tools/research/tplflags.py -f "-fno-gcse|-fno-tree-ter" FILE...

Prints `old -> new FILE FLAG` for each file that a flag brings to zero or
improves by 40%: a large drop is a hint about the source (`-fno-tree-ter`: a
temporary, `-fno-gcse`: a value read twice). Exact ones are moved to DIR/done.
Templates that already name flags are skipped.
"""
import re, shutil, subprocess, sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parents[1])]
import tpl
from tpl import *

FLAGS = (
    '-fno-strength-reduce|-fno-loop-optimize|-fno-ivopts|-fno-tree-loop-optimize|-fno-gcse'
    '|-fno-schedule-insns|-fno-schedule-insns2|-fno-tree-pre|-fno-if-conversion'
    '|-fno-tree-copyrename|-fno-tree-sink|-fno-regmove|-fno-tree-ter|-fno-reorder-blocks'
    '|-fno-crossjumping|-fno-strict-aliasing|-fno-tree-dominator-opts|-fno-cse-follow-jumps'
    '|-fno-tree-dce|-fno-tree-sra|-fno-tree-ccp|-fno-tree-copy-prop|-fno-guess-branch-probability'
    '|-fforce-addr|-fno-rerun-loop-opt|-fno-sched-interblock|-fno-optimize-sibling-calls'
    '|-fno-tree-fre|-fno-tree-ch|-fno-tree-lrs|-fno-section-anchors|-fno-branch-count-reg'
    '|-fno-cse-skip-blocks')


def best(src, addr, flags):
    texts = {i: subst(v, addr) for i, v in enumerate(expand(src)[:12])}
    out = []
    for flag in [''] + flags:
        r = compile_texts(texts, ('-O2 ' + flag).split())
        s = [score(Object(o), addr, aliases(texts[i]))[2] for i, o in r.items() if not isinstance(o, str)]
        out.append((min(s) if s else 9, flag))
    return out[0][0], min(out[1:])


def main():
    args = sys.argv[1:]
    flags = FLAGS
    if args[:1] == ['-f']:
        flags, args = args[1], args[2:]
    solved = 0
    for path in map(Path, args):
        text = path.read_text()
        m = re.search(r'^// for: (\S+)', text, re.M)
        if not m or re.search(r'^// flags:', text, re.M):
            continue
        src = re.sub(r'^// for: .*\n', '', text, flags=re.M).replace('//BODY\n', '')
        try:
            old, (new, flag) = best(src, int(m.group(1), 16), flags.split('|'))
        except Exception as e:
            print('ERR', path, str(e)[:80])
            continue
        if new >= 0.02 and new >= old * 0.6:
            continue
        print(f'{old:.3f} -> {new:.3f} {path} {flag}', flush=True)
        if new > 0.001 or old < 0.001:
            continue
        path.write_text(re.sub(r'^(// for: .*\n)', rf'\1// flags: -O2 {flag}\n', text, count=1, flags=re.M))
        out = subprocess.run([sys.executable, 'tools/research/tpl.py', str(path), '-1'], capture_output=True, text=True).stdout
        if '1/1 match' in out:
            (path.parent / 'done').mkdir(exist_ok=True)
            shutil.move(str(path), str(path.parent / 'done' / path.name))
            solved += 1
            print('OK', path.stem, flag)
        else:
            path.write_text(text)
    print(solved, 'solved')


if __name__ == '__main__':
    main()
