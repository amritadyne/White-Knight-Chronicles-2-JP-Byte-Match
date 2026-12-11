"""Find every function in the original .text and write config/functions.txt
and config/linker_stubs.txt. The USA project took its list from the static
recompiler's analysis; this builds the same list from the executable alone.

    python tools/find_functions.py           # report counts only
    python tools/find_functions.py --write   # also write the two config files

Function starts:
- every code address in .opd (PPC64 ELFv1 gives every compiled function a
  descriptor, static ones included);
- targets of calls (bl) that have no descriptor;
- linker-generated TOC-switching stubs (std r2,40(r1); addis r2,r2,hi;
  addi r2,r2,lo; b target), which have none either.
Each function runs to the next start. Trailing nop words are alignment
padding and are left out, except a nop right after a call: that is the
call's TOC-restore slot (a call that never returns ends its function).
Exception-cleanup tails and other descriptor-less pieces need no merging
here: they are never starts, so they stay inside their function.
"""
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OPD, ROOT, TEXT, Original

NOP = 0x60000000
STD_R2 = 0xF8410028          # std r2,40(r1)


def branch_target(pc, w):
    off = w & 0x03FFFFFC
    if off & 0x02000000:
        off -= 0x04000000
    return off if w & 2 else pc + off


def is_bl(w):
    return w >> 26 == 18 and w & 3 == 1


def is_stub(words, i):
    """A TOC-switching linker stub at word i."""
    return (i + 3 < len(words) and words[i] == STD_R2
            and words[i + 1] >> 16 == 0x3C42           # addis r2,r2,hi
            and words[i + 2] >> 16 == 0x3842           # addi r2,r2,lo
            and words[i + 3] >> 26 == 18 and words[i + 3] & 3 == 0)


def main():
    orig = Original()
    base, end = TEXT
    words = struct.unpack(f'>{(end - base) // 4}I', orig.read(base, end - base))
    opd = orig.read(*OPD)
    described = {struct.unpack_from('>I', opd, i)[0] for i in range(0, len(opd) - 7, 8)}
    described = {a for a in described if base <= a < end}

    stubs = {base + 4 * i for i in range(len(words)) if is_stub(words, i)}
    called = Counter()
    for i, w in enumerate(words):
        if is_bl(w):
            t = branch_target(base + 4 * i, w)
            if base <= t < end:
                called[t] += 1
    extra = {t for t in called if t not in described and t not in stubs}

    starts = sorted(described | stubs | extra)
    functions = []
    padding = 0
    for a, b in zip(starts, starts[1:] + [end]):
        i, j = (a - base) // 4, (b - base) // 4
        while j > i + 1 and words[j - 1] == NOP and not is_bl(words[j - 2]):
            j -= 1
            padding += 1
        functions.append((a, 4 * (j - i)))

    nop_only = [a for a, s in functions if all(w == NOP for w in words[(a - base) // 4:(a - base + s) // 4])]
    print(f'.text {base:#x}-{end:#x}: {len(functions):,} functions')
    print(f'  {len(described):,} from descriptors, {len(extra):,} more call targets, {len(stubs):,} linker stubs')
    print(f'  {padding:,} padding words left out; {len(nop_only)} entries are only nops')
    for a in sorted(extra)[:10]:
        print(f'  call target without a descriptor: {a:#x} ({called[a]} calls)')

    if '--write' in sys.argv:
        header = [
            '# address size   (functions in .text, found by tools/find_functions.py: starts are .opd code addresses,',
            '#                 call targets without a descriptor and linker stubs; sizes run to the next start,',
            '#                 trailing nop padding left out. Exception-cleanup tails and other pieces without a',
            '#                 descriptor stay inside the function before them.)',
        ]
        (ROOT / 'config' / 'functions.txt').write_text(
            '\n'.join(header + [f'{a:08x} {s:x}' for a, s in functions]) + '\n', newline='\n')
        (ROOT / 'config' / 'linker_stubs.txt').write_text(
            '# Linker-generated TOC-switching stubs: std r2,40(r1); addis r2,r2,hi; addi r2,r2,lo; b target.\n'
            '# No source produces them, so they are left out of the totals and of lifting.\n'
            + ''.join(f'{a:08x}\n' for a in sorted(stubs)), newline='\n')
        print('wrote config/functions.txt and config/linker_stubs.txt')


if __name__ == '__main__':
    main()
