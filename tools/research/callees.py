"""Matched functions that call another function than the original does.

    python3 tools/research/callees.py [path-prefix ...]      (default: src/game/)

check.py masks call targets (the linker fills them in), so a function can
match while its source names the wrong callee. This compares, call by call,
the address in the callee's name (fn_ADDR, stub_ADDR or config/symbols.txt)
with the original's. It reads the objects of the last check.py run."""
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check                                                    # noqa: E402


def address_of(name, symbols):
    m = re.fullmatch(r'\.?(?:fn|stub)_([0-9a-f]{8})', name)
    return int(m.group(1), 16) if m else symbols.get(name, symbols.get('.' + name))


def main():
    prefixes = sys.argv[1:] or ['src/game/']
    functions, symbols, orig = check.load_functions(), check.load_symbols(), check.Original()
    bad = skipped = 0
    for obj_path in sorted((check.BUILD / 'obj' / 'src').rglob('*.o')):
        rel = obj_path.relative_to(check.BUILD / 'obj').as_posix()[:-2]
        if not rel.startswith(tuple(prefixes)) or not (check.ROOT / rel).exists():
            continue
        obj = check.Object(obj_path)
        for name, section, start, size in obj.functions():
            address = address_of(symbols and name, symbols)
            if name.startswith('.stub_') or address not in functions:
                continue
            ours = obj.section_bytes(section)[start:start + size]
            theirs = orig.read(address, functions[address])
            if not check.compare(ours, theirs, check.reloc_masks(obj, section, start, size))[1]:
                continue
            mine = [(o, s) for o, t, s in sorted(obj.relocations.get(section, []), key=lambda r: r[0])
                    if t in check.REL24 and start <= o < start + size]
            his = []
            for i in range(0, len(theirs) - 3, 4):
                w = struct.unpack('>I', theirs[i:i + 4])[0]
                if w >> 26 == 18:
                    d = w & 0x03FFFFFC
                    d -= (d & 0x02000000) << 1
                    if w & 1 or not address <= address + i + d < address + len(theirs):
                        his.append(address + i + d)
            if len(mine) != len(his):
                skipped += 1                                 # a call of itself, or a branch between its parts
                continue
            for (o, s), target in zip(mine, his):
                callee = s if isinstance(s, str) else obj.symbols[s]['name']
                want = address_of(callee, symbols)
                if want is not None and want != target:
                    print(f'{address:08x} {rel}: calls {callee}, the original {target:08x}')
                    bad += 1
    print(f'{bad} calls of another function ({skipped} functions not comparable)')


if __name__ == '__main__':
    main()
