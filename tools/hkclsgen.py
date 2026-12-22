"""Havok reflection static initializers (src/hkcls/): the functions GCC
makes for a reflection file's globals, `if (a0 == 1 && a1 == 0xffff)` then
hkClass constructors (fn_00c92cd0) and 16-byte type-info objects.

The lifter writes the type info as four member stores; GCC schedules them
in another order than the original's inlined constructor (fn_00eff294:
f_c, f_0, f_8, f_4 there). Written as a placement new of a struct with a
constructor, and with the member, enum and default arrays passed to the
hkClass constructor defined in the file (as in a reflection file: declared
extern, GCC allocates the two stack arguments' registers the other way),
they match. Each function is written in a few forms; the first that
matches is kept, one file per function.

    python tools/hkclsgen.py            # --dry: only report what matches

It rewrites src/hkcls/ only, so it counts as a pipeline (not alongside
another); permute_all.sh runs it after hkgen.py.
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
import lift
from lift import arity_finder, file_text, short_name

OUT = ROOT / 'src' / 'hkcls'
HKCLASS = 0x00c92cd0                    # hkClass::hkClass, 13 arguments and this
ARRAY_ARGS = (4, 6, 8, 10, 11)          # interfaces, enums, members, defaults, attributes
PRELUDE = '''// The type info's constructor and placement new (hkclsgen.py).
struct hkcls_ti {
    void* m_0; void* m_4; void* m_8; u32 m_c;
    hkcls_ti(void* a, void* b, void* c, u32 d) : m_0(a), m_4(b), m_8(c), m_c(d) {}
};
inline void* operator new(unsigned int, void* p) { return p; }'''


def calls_hkclass(address, words):
    for i, w in enumerate(words):
        if w >> 26 == 18 and w & 3 == 1:
            off = w & 0x3FFFFFC
            if off & 0x2000000:
                off -= 0x4000000
            if address + 4 * i + off == HKCLASS:
                return True
    return False


STORE = re.compile(r'^    \(&(g_\w+)\)->f_([048c]) = \((?:void\*|u32)\)\((.+)\);$')


def type_infos(code):
    """code with each run of four stores to members 0, 4, 8 and c of one
    global written as a placement new of hkcls_ti, or None if none."""
    lines = code.split('\n')
    out, i, n = [], 0, 0
    while i < len(lines):
        run = [STORE.match(l) for l in lines[i:i + 4]]
        if all(run) and len({m.group(1) for m in run}) == 1 and {m.group(2) for m in run} == set('048c'):
            v = {m.group(2): m.group(3) for m in run}
            out.append(f'    new ((void*)&{run[0].group(1)}) hkcls_ti((void*)({v["0"]}), (void*)({v["4"]}), '
                       f'(void*)({v["8"]}), (u32)({v["c"]}));')
            i += 4
            n += 1
            continue
        out.append(lines[i])
        i += 1
    return '\n'.join(out) if n else None


def guarded(code):
    """The two early returns on a0 and a1 as one if around the rest."""
    m = re.match(r'(.*?\{\n(?:    [^\n]*;\n)*?)'
                 r'    if \(\(int\)\(a0\) != \(int\)\(1\)\) \{\n        return;\n    \}\n'
                 r'    if \((.+?) != \(int\)\((65535|-1)\)\) \{\n        return;\n    \}\n(.*)\n\}$', code, re.S)
    if not m:
        return None
    cond = f'{m.group(2)} == (int)({m.group(3)})'
    body = '\n'.join('    ' + l if l.strip() else l for l in m.group(4).split('\n'))
    return f'{m.group(1)}    if ((int)(a0) == (int)(1) && {cond}) {{\n{body}\n    }}\n}}'


def array_names(code):
    """The globals passed as array arguments of the hkClass constructors."""
    names = set()
    for m in re.finditer(r'\bfn_00c92cd0\(', code):
        depth, start, args = 0, m.end() - 1, []
        j = start
        for j in range(start, len(code)):
            if code[j] == '(':
                depth += 1
            elif code[j] == ')':
                depth -= 1
                if depth == 0:
                    break
        args = [a.strip() for a in lift._split_args(code[start + 1:j]) or []]
        for k in ARRAY_ARGS:
            if k < len(args):
                a = re.fullmatch(r'\(void\*\)\((g_\w+)\)', args[k])
                if a:
                    names.add((a.group(1), k))
    return names


def defined(decls, arrays, kind):
    """decls with the extern char arrays among `arrays` defined here, each
    in a section of its own (in one section GCC reaches them from one TOC
    slot plus offsets; the original has a slot each): kind 0 static const
    members and static others, 1 all static, 2 all static const, 3 as 0
    in the default sections."""
    out = []
    for d in decls:
        m = re.fullmatch(r'extern char (g_\w+)\[\];', d)
        ks = {k for n, k in arrays if m and n == m.group(1)}
        if ks:
            const = kind == 2 or (kind in (0, 3) and 8 in ks)
            sec = '' if kind == 3 else f' __attribute__((section(".{"rodata" if const else "data"}.{m.group(1)}")))'
            d = f'static {"const " if const else ""}int {m.group(1)}[4]{sec} = {{1, 2, 3, 4}};'
        out.append(d)
    return out


def forms(decls, code):
    ti = type_infos(code)
    arrays = array_names(code)
    bodies = [b for b in (ti, ti and guarded(ti), guarded(code)) if b]
    out = []
    for b in bodies:
        for kind in (0, 1, 2, 3) if arrays else (0,):
            out.append((defined(decls, arrays, kind), b))
        if arrays:
            out.append((decls, b))
    return out


def source(calls, address, decls, code):
    text = file_text([f'// Generated by tools/hkclsgen.py: a Havok reflection static initializer.'],
                     calls, [(address, decls, code)])
    return text.replace('#include "wkc2.h"\n', '#include "wkc2.h"\n' + PRELUDE + '\n', 1)


def main():
    orig, functions = Original(), load_functions()
    units = load_units()
    starts = [u[1] for u in units]

    def unit_of(address):
        i = bisect.bisect_right(starts, address) - 1
        return units[i][0] if i >= 0 and address < units[i][2] else 'unknown'
    overrides = load_flags()

    def flags_of(rel):
        return next((f for pattern, f in overrides if fnmatch.fnmatch(rel, pattern)), CFLAGS)
    report = json.loads((ROOT / 'progress' / 'report.json').read_text(encoding='utf-8'))
    matched = {int(f['metadata']['virtualAddress']) for u in report['units'] for f in u.get('functions', [])
               if float(f.get('fuzzyMatchPercent', 0)) == 100.0}
    for f in OUT.glob('*.cpp') if OUT.exists() else ():          # this tool's own matches: redo them
        matched -= {int(m, 16) for m in re.findall(r'^void fn_([0-9a-f]{8})\(', f.read_text(), re.M)}
    arity = arity_finder(orig, functions)
    texts, info = {}, {}
    for address, size in sorted(functions.items()):
        if address in matched or size // 4 > lift.MAX_WORDS:
            continue
        words = struct.unpack(f'>{size // 4}I', orig.read(address, size))
        if not calls_hkclass(address, words):
            continue
        try:
            result = lift.lift(address, words, arity)
        except Exception:
            result = None
        if result is None or not result[1].startswith('void fn_') or '(int a0, int a1)' not in result[1].split('\n')[0]:
            continue
        decls, code, calls = result
        unit = unit_of(address)
        rel = f'src/hkcls/{short_name(unit)}_{address:08x}.cpp'
        for k, (d, c) in enumerate(forms(decls, code)):
            name = f'{address:08x}_{k}'
            texts[name] = source(calls, address, d, c)
            info[name] = (address, rel)
    compiled = compile_texts(texts, {name: flags_of(rel) for name, (_, rel) in info.items()})
    found, best = {}, {}
    for name in sorted(compiled):
        address, rel = info[name]
        result = compiled[name]
        if isinstance(result, str) or address in found:
            continue
        obj = Object(result)
        for sym, section, start, size in obj.functions():
            if sym == f'.fn_{address:08x}':
                ours = obj.section_bytes(section)[start:start + size]
                fuzzy, exact = compare(ours, orig.read(address, functions[address]), reloc_masks(obj, section, start, size))
                if fuzzy > best.get(address, (-1, ''))[0]:
                    best[address] = (fuzzy, name)
                if exact:
                    found[address] = (rel, texts[name])
    print(f'{len({a for a, _ in info.values()})} static initializers, {len(info)} forms: {len(found)} match')
    if '--dry' in sys.argv:                  # report only (build/hkclsgen_dry.txt lists the matches)
        (ROOT / 'build' / 'hkclsgen_dry.txt').write_text(''.join(f'{a:08x} {f:6.2f}% {n}\n' for a, (f, n) in sorted(best.items())))
        return
    shutil.rmtree(OUT, ignore_errors=True)
    if found:
        OUT.mkdir(parents=True)
    for address, (rel, text) in sorted(found.items()):
        (ROOT / rel).write_text(text, encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
