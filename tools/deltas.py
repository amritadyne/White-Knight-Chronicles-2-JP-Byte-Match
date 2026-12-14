"""Group the lifter's near-misses by which instructions differ: for each
function that compiles but does not match, the instructions ours has extra
and the ones it lacks, by kind (registers and order ignored). Large groups
are patterns worth teaching the lifter or the permuter; one group's
functions are often copies of one shape (same size).

Needs objects of unpruned lifter output and a check log of them:

    python tools/lift.py > /dev/null
    python tools/check.py -v > build/nearmiss_check.log
    python tools/deltas.py build/nearmiss_check.log            # the groups
    python tools/deltas.py build/nearmiss_check.log 3          # functions of group 3, with sizes
    python tools/deltas.py build/nearmiss_check.log --bytes    # groups ranked by code bytes
    git checkout -- src config progress; git clean -fd src/lift  # restore the committed output

Do not run it while a pipeline runs: the first two commands rewrite src/lift.
"""
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, Object, Original, load_functions
from nearmiss import kind, name

NOP, TOC_RESTORE = 0x60000000, 0xE8410028


def kinds(code):
    out = Counter()
    for i in range(0, len(code) - 3, 4):
        x = int.from_bytes(code[i:i + 4], 'big')
        if x not in (NOP, TOC_RESTORE):
            out[name(kind(x))] += 1
    return out


def label(c):
    return ','.join(f'{n}x{k}' if k > 1 else n for n, k in sorted(c.items())) or '-'


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    log = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
    misses = {int(m.group(1), 16) for m in re.finditer(r'^([0-9a-f]{8}) +[\d.]+% (?!MATCH)', log, re.M)}
    by_bytes = '--bytes' in sys.argv
    args = [a for a in sys.argv[2:] if a != '--bytes']
    show = int(args[0]) if args else None
    orig, functions = Original(), load_functions()
    groups, members, same, nbytes, same_bytes = Counter(), {}, 0, Counter(), 0
    for path in (ROOT / 'build' / 'obj' / 'src' / 'lift').glob('*.o'):
        obj = Object(path)
        for fname, section, start, size in obj.functions():
            m = re.fullmatch(r'\.fn_([0-9a-f]{8})', fname)
            if not m or int(m.group(1), 16) not in misses:
                continue
            address = int(m.group(1), 16)
            theirs = kinds(orig.read(address, functions[address]))
            ours = kinds(obj.section_bytes(section)[start:start + size])
            if theirs == ours:
                same += 1
                same_bytes += functions[address]
                continue
            key = (label(ours - theirs), label(theirs - ours))
            groups[key] += 1
            nbytes[key] += functions[address]
            members.setdefault(key, []).append(address)
    print(f'{same} near-misses ({same_bytes} bytes) have the same instructions (order or registers differ); '
          f'{sum(groups.values())} ({sum(nbytes.values())} bytes) differ in which instructions:')
    print('   #  count   bytes  ours extra                    ours lacks                    e.g.')
    ranked = nbytes.most_common(40) if by_bytes else groups.most_common(40)
    for i, (key, _) in enumerate(ranked, 1):
        print(f'{i:4d}  {groups[key]:5d}  {nbytes[key]:6d}  {key[0]:<28.28}  {key[1]:<28.28}  {members[key][0]:08x}')
        if i == show:
            sizes = Counter(functions[a] for a in members[key])
            print(f'        sizes: {", ".join(f"{s} bytes x{n}" for s, n in sizes.most_common(8))}')
            print('        ' + ' '.join(f'{a:08x}' for a in sorted(members[key])[:int(__import__("os").environ.get("DELTAS_MAX", "60"))]))


if __name__ == '__main__':
    main()
