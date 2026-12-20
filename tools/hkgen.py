"""Havok's hkArray inlines written as source: small Havok functions that
are one inlined hkArray<T> method on a member, which the lifter cannot
write back (it splits the reserve call's two paths and takes the r3 left
by the call for a return value).

hkArray<T> is { T* m_data; int m_size; int m_capacityAndFlags; } with the
capacity in the low 30 bits (CAPACITY_MASK 0x3fffffff; the top bits are
flags). pushBack(e) is

    if (m_size == (m_capacityAndFlags & CAPACITY_MASK))
        hkArrayUtil::_reserveMore(this, sizeof(T));
    m_data[m_size++] = e;

so a function `void X::addY(T e) { m_ys.pushBack(e); }` compiles to an
`addi r31,r3,<member>`, the capacity test and one call (fn_00e05e58).
For every unmatched Havok function with the capacity mask and one call,
this tries the member at the offset the code adds to r3 (or 0), the
element types u32/void*/u8/u16/u64/float and the value by value or by
const reference; compiled with the unit's flags, matches go to src/hk/.

    python tools/hkgen.py          # writes src/hk/

Needs a current progress/report.json (only unmatched functions are tried);
its own earlier matches are redone.
"""
import bisect
import fnmatch
import json
import re
import shutil
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import compare, compile_texts, reloc_masks
from common import CFLAGS, ROOT, Object, Original, load_flags, load_functions, load_units
from lift import short_name

HK = ROOT / 'src' / 'hk'
HAVOK = (0xbd0000, 0x1014000)
MAX_BYTES = 400
TYPES = ['u32', 'void*', 'u8', 'u16', 'u64', 'float']


def bl_targets(address, words):
    out = []
    for i, w in enumerate(words):
        if w >> 26 == 18 and w & 3 == 1:
            d = w & 0x3FFFFFC
            if d & 0x2000000:
                d -= 0x4000000
            out.append(address + 4 * i + d)
    return out


def has_capacity_mask(words):
    """clrlwi rX,rY,2 (rlwinm rX,rY,0,2,31): m_capacityAndFlags & 0x3fffffff."""
    return any(w >> 26 == 21 and (w >> 11) & 31 == 0 and (w >> 6) & 31 == 2 and (w >> 1) & 31 == 31 for w in words)


def member_offsets(words):
    """Offsets added to r3 (addi rX,r3,d), and 0."""
    offs = [w & 0xFFFF for w in words if w >> 26 == 14 and (w >> 16) & 31 == 3 and 0 < w & 0xFFFF < 0x8000]
    return list(dict.fromkeys(offs + [0]))


def push_back(address, callee, off, ty, by_ref):
    tag = f'hk_{address:08x}'
    param = f'const {ty}&' if by_ref else ty
    pad = f'    char pad[{off}];\n' if off else ''
    return (f'struct {tag}_arr {{\n'
            f'    {ty}* m_data;\n    int m_size;\n    int m_capacityAndFlags;\n'
            f'    void pushBack({param} e) {{\n'
            f'        if (m_size == (m_capacityAndFlags & 0x3fffffff))\n'
            f'            fn_{callee:08x}(this, sizeof({ty}));\n'
            f'        m_data[m_size++] = e;\n    }}\n}};\n'
            f'struct {tag} {{\n{pad}    {tag}_arr m_array;\n}};\n'
            f'void fn_{address:08x}({tag}* a0, {param} a1) {{\n    a0->m_array.pushBack(a1);\n}}\n')


def file_text(header, callees, bodies):
    lines = list(header) + ['#include "wkc2.h"', '', 'extern "C" {', '']
    lines += [f'void fn_{c:08x}(void*, int);' for c in sorted(callees)] + ['']
    for b in bodies:
        lines.append(b)
    lines.append('}')
    return '\n'.join(lines) + '\n'


def main():
    orig, functions = Original(), load_functions()
    units = load_units()
    starts = [u[1] for u in units]
    def unit_of(address):
        i = bisect.bisect_right(starts, address) - 1
        return units[i][0] if i >= 0 and address < units[i][2] else 'unknown'
    overrides = load_flags()
    def flags_of(unit):
        rel = f'src/hk/{short_name(unit)}.cpp'
        return next((f for pattern, f in overrides if fnmatch.fnmatch(rel, pattern)), CFLAGS)
    report = json.loads((ROOT / 'progress' / 'report.json').read_text(encoding='utf-8'))
    matched = {int(f['metadata']['virtualAddress']) for u in report['units'] for f in u.get('functions', [])
               if float(f.get('fuzzyMatchPercent', 0)) == 100.0}
    for f in HK.glob('*.cpp') if HK.exists() else ():          # this tool's own matches: redo them
        matched -= {int(m, 16) for m in re.findall(r'^void fn_([0-9a-f]{8})\(hk_', f.read_text(), re.M)}
    texts, info = {}, {}
    for address, size in sorted(functions.items()):
        if not HAVOK[0] <= address < HAVOK[1] or address in matched or size > MAX_BYTES:
            continue
        words = struct.unpack(f'>{size // 4}I', orig.read(address, size))
        calls = bl_targets(address, words)
        if len(set(calls)) != 1 or not has_capacity_mask(words):
            continue
        unit = unit_of(address)
        for off in member_offsets(words):
            for ty in TYPES:
                for by_ref in (False, True):
                    body = push_back(address, calls[0], off, ty, by_ref)
                    name = f'{address:08x}_{len(info)}'
                    texts[name] = file_text([], {calls[0]}, [body])
                    info[name] = (address, unit, calls[0], body)
    flags = {name: flags_of(info[name][1]) for name in texts}
    compiled = compile_texts(texts, flags)
    found = {}
    for name, result in compiled.items():
        address = info[name][0]
        if isinstance(result, str) or address in found:
            continue
        obj = Object(result)
        for sym, section, start, size in obj.functions():
            if sym == f'.fn_{address:08x}':
                ours = obj.section_bytes(section)[start:start + size]
                if compare(ours, orig.read(address, functions[address]), reloc_masks(obj, section, start, size))[1]:
                    found[address] = info[name]
    shutil.rmtree(HK, ignore_errors=True)
    by_unit = {}
    for address, (_, unit, callee, body) in sorted(found.items()):
        by_unit.setdefault(unit, []).append((callee, body))
    if by_unit:
        HK.mkdir(parents=True)
    header = ['// Generated by tools/hkgen.py: Havok functions of unit {} that are one',
              '// inlined hkArray method (names are placeholders).']
    for unit, items in by_unit.items():
        text = file_text([header[0].format(unit), header[1]], {c for c, _ in items}, [b for _, b in items])
        (HK / f'{short_name(unit)}.cpp').write_text(text, encoding='utf-8', newline='\n')
    print(f'{len(set(i[0] for i in info.values()))} candidates, {len(texts)} variants: {len(found)} match')


if __name__ == '__main__':
    main()
