"""Find which units hold code from a known source file: the executable keeps
the source paths of assert and error messages (game code, the Level-5 mx
engine, SGX sound, Havok). A function that loads such a path through its
TOC is compiled from that file.

    python tools/source_paths.py      # path -> functions -> units, to build/source_paths.txt

It only reports. Rename units in config/units.txt by hand (or from this
report), never while a pipeline runs: the lifter names src/ files by unit.
"""
import bisect
import re
import struct
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import BUILD, OPD, Original, load_functions, load_units

PATH = re.compile(rb'[\x20-\x7e]{1,160}\.(?:cpp|c|h|inl|hpp)\x00')


def s16(v):
    return v - 0x10000 if v & 0x8000 else v


def main():
    orig = Original()
    d = orig.data
    functions = load_functions()
    units = load_units()
    starts = [u[1] for u in units]

    # Path strings by address (file offset -> address through the segments).
    strings = {}
    for m in PATH.finditer(d):
        for va, off, size in orig.segments:
            if off <= m.start() < off + size:
                strings[va + m.start() - off] = m.group()[:-1].decode()
    # TOC words pointing at them.
    slots = defaultdict(str)
    for va, off, size in orig.segments:
        seg = d[off:off + size]
        for i in range(0, len(seg) - 3, 4):
            w = struct.unpack_from('>I', seg, i)[0]
            if w in strings:
                slots[va + i] = strings[w]
    # Each function's TOC base, from its descriptor.
    opd = orig.read(*OPD)
    toc_of = {}
    for i in range(0, len(opd) - 7, 8):
        code, toc = struct.unpack_from('>II', opd, i)
        toc_of.setdefault(code, toc)

    users = defaultdict(set)          # path -> functions
    for a, s in functions.items():
        toc = toc_of.get(a)
        if toc is None:
            continue
        words = struct.unpack(f'>{s // 4}I', orig.read(a, s))
        high = {}                     # register -> addis r2 high part
        for w in words:
            op, rt, ra, imm = w >> 26, (w >> 21) & 31, (w >> 16) & 31, w & 0xFFFF
            if op == 15 and ra == 2:                         # addis rT,r2,hi
                high[rt] = s16(imm) << 16
                continue
            if op in (32, 14) and (ra == 2 or ra in high):  # lwz / addi rT,d(rA)
                slot = toc + (high.get(ra, 0) if ra != 2 else 0) + s16(imm)
                if slot in slots:
                    users[slots[slot]].add(a)
                elif op == 14 and slot in strings:          # address computed directly
                    users[strings[slot]].add(a)

    lines = []
    for path in sorted(strings.values()):
        fns = sorted(users.get(path, ()))
        named = sorted({units[bisect.bisect(starts, a) - 1][0] for a in fns})
        lines.append(f'{path}\n  {len(fns)} functions: ' + ' '.join(f'{a:08x}' for a in fns[:12])
                     + ('' if len(fns) <= 12 else ' ...') + f'\n  units: {" ".join(named) or "-"}')
    BUILD.mkdir(exist_ok=True)
    (BUILD / 'source_paths.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    found = sum(1 for p in strings.values() if users.get(p))
    print(f'{len(strings)} source paths, {found} loaded by code; report in build/source_paths.txt')


if __name__ == '__main__':
    main()
