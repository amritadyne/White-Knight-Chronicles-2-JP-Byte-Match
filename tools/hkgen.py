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
import lift
from lift import arity_finder, short_name

HK = ROOT / 'src' / 'hk'
SYMBOLS = ROOT / 'config' / 'symbols_hk.txt'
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


# ------------------------------------------------------------ destructors

ARRAY_FREE = re.compile(
    r'    if \(\(int\)\((.+?)\) >= \(int\)\(0\)\) \{\n'
    r'        (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\(u32\)\((?:\(&tls_\w+\)->f_0|FIELD\(u32, tls_\w+, 0\))\), \(u32\)\((.+?)\), (.+?), \(int\)\((\d+)\)(?:, [^\n]*)?\);\n'
    r'    \}\n')
VT = re.compile(r'    a0->f_0 = \(void\*\)\(g_\w+\);\n')
DEL = re.compile(r'    (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\(u32\)\((?:\(&tls_\w+\)->f_0|FIELD\(u32, tls_\w+, 0\))\), \((?:u32|void\*)\)\(a0\), \((?:int|u32|u16)\)\(a0->f_4\), \(int\)\((\d+)\)(?:, [^\n]*)?\);\n')


def _cap_offset(text):
    """The member offset of an hkArray whose m_capacityAndFlags the lifter
    wrote as text, or None."""
    m = re.fullmatch(r'\(\(u32\*\)\(&a0->f_([0-9a-f]+)\)\)\[2\]', text)
    if m:
        return int(m.group(1), 16)
    m = re.fullmatch(r'FIELD\(u32, \(&a0->f_([0-9a-f]+)\), 8\)', text)
    if m:
        return int(m.group(1), 16)
    m = re.fullmatch(r'a0->f_([0-9a-f]+)', text)
    if m and int(m.group(1), 16) >= 8:
        return int(m.group(1), 16) - 8
    m = re.fullmatch(r'FIELD\(u32, a0, (\d+)\)', text)
    if m and int(m.group(1)) >= 8:
        return int(m.group(1)) - 8
    return None


def _elem_size(text):
    """sizeof(T) from the lifter's (cap & mask) * sizeof(T): shifts and a
    difference or sum of shifts (48 = <<6 - <<4), a shift that drops the
    flag bits itself (<<2 and up), (cap << 1) & 0x7ffffffe; or None."""
    if '0x3fffffff' not in text:
        if '<< 1) & 0x7ffffffe' in text:
            return 2
        sh = [int(x) for x in re.findall(r'<< (\d+)\)', text)]
        return 1 << sh[0] if len(sh) == 1 and sh[0] >= 2 else None
    mul = re.findall(r'& 0x3fffffff\) \* (\d+)\)', text)      # the lifter's shift_mults multiply
    if len(mul) == 1:
        return int(mul[0])
    sh = [int(x) for x in re.findall(r'& 0x3fffffff\) << (\d+)\)', text)]
    if len(sh) == 2 and ') - (int)(' in text:
        return (1 << sh[0]) - (1 << sh[1])
    if len(sh) == 2 and ') + (int)(' in text:
        return (1 << sh[0]) + (1 << sh[1])
    if len(sh) == 1:
        return 1 << sh[0]
    if not sh:
        return 1
    return None


MEMBER_DTOR = re.compile(r'    (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\(void\*\)\(\(&a0->f_([0-9a-f]+)\)\)\);\n')
PTR_RELEASE = re.compile(r'    if \(\(int\)\(a0->f_([0-9a-f]+)\) != \(int\)\(0\)\) \{\n'
                         r'        (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\((?:void\*|u32)\)\(a0->f_\1\)\);\n    \}\n')
PTR_CLEAR = re.compile(r'    if \(\(int\)\(a0->f_([0-9a-f]+)\) != \(int\)\(0\)\) \{\n'
                       r'        (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\((?:void\*|u32)\)\(a0->f_\1\)\);\n'
                       r'        (?:\(\(u32\*\)\(&a0->f_\1\)\)\[0\]|a0->f_\1) = \((?:u32|void\*)\)\(0\);\n    \}\n')
ELEM_LOOP = re.compile(
    r'    if \(\(int\)\(\(\(u32\*\)\(&a0->f_([0-9a-f]+)\)\)\[1\]\) > \(int\)\(0\)\) \{\n(?:        [^\n]*\n)*?'
    r'        do \{\n            (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\((?:u32|void\*)\)\(FIELD\(u32, \(int\)\(\(u32\)\(v\d+\) << (\d+)\) '
    r'\+ \(int\)\(\(\(u32\*\)\(&a0->f_\1\)\)\[0\]\), 0\)\)\);\n(?:            [^\n]*\n)*?        \} while [^\n]*\n    \}\n')
PTR_MEMBER = re.compile(r'    (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\((?:void\*|u32)\)\(a0->f_([0-9a-f]+)\)\);\n')
BASE_DTOR = re.compile(r'    (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\((?:void\*|u32)\)\(a0\)\);\n')


MI_VT = re.compile(r'    a0->f_([0-9a-f]+) = \(void\*\)\(\(&\(&g_\w+\)->f_([0-9a-f]+)\)\);\n')
MI_VT0 = re.compile(r'    a0->f_0 = \(void\*\)\(\(&g_\w+\)\);\n')
MI_BASE = re.compile(r'    (?:a0->f_([0-9a-f]+)|\(\(void\*\*\)\(&a0->f_([0-9a-f]+)\)\)\[0\]) = \(void\*\)\(g_\w+\);\n')


EARLY = re.compile(
    r'    a0->f_0 = \(void\*\)\(g_\w+\);\n'
    r'    if \(\(int\)\(a0->f_4\) == \(int\)\(0\)\) \{\n((?:        a0->f_0 = \(void\*\)\(g_\w+\);\n)+)'
    r'(        (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\(u32\)\(\(&tls_\w+\)->f_0\), \(void\*\)\(a0\), \(u16\)\(a0->f_4\), \(int\)\(\d+\)\);\n)?'
    r'        return;\n    \}\n'
    r'    (?:t\d+ = )?fn_[0-9a-f]{8}(?:_\d+)?\(\(u32\)\(\(&tls_\w+\)->f_0\), \((?:u32|void\*)\)\(a0->f_([0-9a-f]+)\), '
    r'\((?:int|u16)\)\(\(int\)a0->f_([0-9a-f]+)\), \(int\)\((\d+)\)\);\n((?:    a0->f_0 = \(void\*\)\(g_\w+\);\n)+)')


def _items(rest, last):
    """The members one level destroys (see dtor_shape): (items, rest, last
    offset), items None for a shape not read."""
    items = []
    while True:                                                   # the destructor's body: pointers released
        p = PTR_RELEASE.match(rest)
        if p:
            items.append(('p', int(p.group(1), 16)))
        elif ELEM_LOOP.match(rest):                               # each element's pointer released
            p = ELEM_LOOP.match(rest)
            items.append(('l', int(p.group(1), 16), 1 << int(p.group(2))))
        else:
            p = PTR_CLEAR.match(rest)
            if not p:
                break
            items.append(('n', int(p.group(1), 16)))
        rest = rest[p.end():]
    while True:
        a = ARRAY_FREE.match(rest)
        if a:
            off = _cap_offset(a.group(1))
            size = _elem_size(a.group(3))
            if off is None or size is None:
                return None, rest, last
            item = ('a', off, size, int(a.group(4)))
        elif MEMBER_DTOR.match(rest):
            a = MEMBER_DTOR.match(rest)
            off = int(a.group(1), 16)
            item = ('o', off)
        elif PTR_MEMBER.match(rest):
            a = PTR_MEMBER.match(rest)
            off = int(a.group(1), 16)
            item = ('u', off)                                      # a member holding a pointer it releases
        else:
            break
        if not off or last is not None and off >= last or any(i[0] in 'pn' and i[1] == off for i in items):
            return None, rest, last
        if item[0] == 'a' and any(i[0] == 'l' and i[1] == off and i[2] != item[2] for i in items):
            return None, rest, last
        items.append(item)
        last = off
        rest = rest[a.end():]
    return items, rest, last


def _tail(rest, levels):
    """The call on this, the delete and the end: (mc, ext) or None."""
    ext = False
    b = BASE_DTOR.match(rest)
    if b and levels:
        ext = True
        rest = rest[b.end():]
    mc = None
    d = DEL.match(rest)
    if d:
        mc = int(d.group(1))
        rest = rest[d.end():]
    if rest != '}':
        return None
    return mc, ext


def dtor_shape(code):
    """(levels, operator delete's memory class or None, external base,
    secondary bases) of a lifted destructor: per vtable store (most
    derived first) the members that level destroys, offsets falling:
    ('a', offset, element size, class) an hkArray freed, ('o', offset) a
    member object's out-of-line destructor, ('p'/'n'/'u'/'l') pointers
    released; then maybe a call on this (the destructor of a base defined
    elsewhere) and Havok's inline operator delete. With multiple
    inheritance (the secondary vtables stored first, at their offsets)
    the levels are the class's own and one empty level per primary base
    store after them, and secondary bases {offset: levels}. None for
    another shape."""
    m = re.match(r'^void fn_[0-9a-f]{8}\(unk_\w+_a0\* a0\) \{\n(?:    (?:int|u32|void\*) [tv]\d+;\n)*', code)
    if not m:
        return None
    rest = code[m.end():]
    e = EARLY.match(rest)                    # if (m_memSizeAndFlags) free a buffer (GCC duplicated the tail)
    if e:
        n = e.group(6).count('\n')
        if e.group(1).count('\n') != n:
            return None
        p, s = int(e.group(3), 16), int(e.group(4), 16)
        if p < 8 or s < 8 or p == s:
            return None
        levels = [[('c', p, s, int(e.group(5))), ('cn', s)]] + [[] for _ in range(n)]
        t = _tail(rest[e.end():], levels)
        if t is None or (t[0] is None) != (e.group(2) is None) or t[1]:
            return None
        return levels, t[0], False, {}
    if MI_VT.match(rest):
        second = []
        prim = False
        while True:
            x = MI_VT.match(rest)
            if x:
                second.append((int(x.group(1), 16), int(x.group(2), 16)))
            elif MI_VT0.match(rest) and not prim:
                x = MI_VT0.match(rest)
                prim = True
            else:
                break
            rest = rest[x.end():]
        vto = dict(second)                                          # offset -> its vtable's place in the group
        second = [o for o, _ in second]
        if not prim or len(set(second)) != len(second) or 0 in second:
            return None
        items, rest, last = _items(rest, None)
        if items is None:
            return None
        counts = {}
        while MI_BASE.match(rest):
            x = MI_BASE.match(rest)
            off = int(x.group(1) or x.group(2), 16)
            counts[off] = counts.get(off, 0) + 1
            rest = rest[x.end():]
        if set(counts) - {0} != set(second) or not counts.get(0):
            return None
        s = sorted(second)
        if any(b - a != 4 for a, b in zip(s, s[1:])) or any(i[1] < s[-1] + 4 for i in items if i[0] != 'l'):
            return None
        levels = [items] + [[] for _ in range(counts[0])]
        t = _tail(rest, levels)
        if t is None:
            return None
        return levels, t[0], t[1], {o: (counts[o], vto[o]) for o in s}
    levels = []
    last = None
    while VT.match(rest):
        rest = rest[VT.match(rest).end():]
        items, rest, last = _items(rest, last)
        if items is None:
            return None
        levels.append(items)
    t = _tail(rest, levels)
    if t is None or not levels or not any(levels) and t[0] is None and not t[1]:
        return None
    return levels, t[0], t[1], {}


def dtor_source(address, shape, chain, mem=0, lf=0):
    """C++ for a destructor shape: chain is the kinds of the base levels
    from the root ('v' an inline virtual destructor, 'i' implicit, 'x' an
    out-of-line one defined elsewhere, root only); the shape's levels
    after the first go to the chain's last levels; mem is the level
    holding hkReferencedObject's m_memSizeAndFlags (operator delete's
    size); lf the form of element loops (0 testing m_size each time, 1 a
    copy of it)."""
    levels, mc, ext, mi = shape
    looped = {it[1]: it[2] for lv in levels for it in lv if it[0] == 'l'}
    for lv in levels:
        if any(it[0] == 'l' and not any(j[0] == 'a' and j[1] == it[1] for j in lv) for it in lv):
            return None
    tag = f'hkd_{address:08x}'
    gdel = ext and chain[0] != 'x'                     # the call on this is ::operator delete (a D0)
    if chain[0] == 'x' and not ext or gdel and mc is not None or len(levels) - 1 > len(chain) - (chain[0] == 'x'):
        return None
    owned = {len(chain) - k: arr for k, arr in enumerate(levels[1:], 1)}   # chain index -> members
    sized = mc is not None or any(it[0] == 'c' for lv in levels for it in lv)   # m_memSizeAndFlags present
    pos = 8 if sized else 4
    k = 0
    pre = []
    ordered = sorted((it for lv in levels for it in lv if it[0] != 'l'), key=lambda it: it[1])
    if len({it[1] for it in ordered}) != len(ordered):
        return None
    following = {it[1]: (ordered[i + 1][1] if i + 1 < len(ordered) else None) for i, it in enumerate(ordered)}
    def members(items):
        nonlocal pos, k
        out = []
        for it in sorted((i for i in items if i[0] != 'l'), key=lambda it: it[1]):   # declared first, destroyed last
            off = it[1]
            if off < pos:
                return None
            if off > pos:
                out.append(f'char pad{k}[{off - pos}];')
            if it[0] == 'a':
                if off in looped:
                    out.append(f'hk_oarr{lf}<hk_r{it[2]}, {it[3]}> m_a{off:x};')
                else:
                    out.append(f'hk_array<hk_e{it[2]}, {it[3]}> m_a{off:x};')
                pos = off + 12
            elif it[0] in 'pn':
                out.append(f'hk_ref* m_p{off:x};')
                pos = off + 4
            elif it[0] == 'c':
                out.append(f'void* m_c{off:x};')
                pos = off + 4
            elif it[0] == 'cn':
                out.append(f'int m_n{off:x};')
                pos = off + 4
            elif it[0] == 'u':
                out.append(f'hk_holder m_u{off:x};')
                pos = off + 4
            else:
                nxt = following[off]
                n = max(1, (nxt - off) if nxt is not None else 4)
                pre.append(f'struct {tag}_m{k} {{ ~{tag}_m{k}() throw(); char b[{n}]; }};')
                out.append(f'{tag}_m{k} m_o{k};')
                pos = off + n
            k += 1
        return out
    def release(items):
        def one(it):
            o = f'{it[1]:x}'
            if it[0] == 'p':
                return f' if (m_p{o}) m_p{o}->release();'
            if it[0] == 'n':
                return f' if (m_p{o}) {{ m_p{o}->release(); m_p{o} = 0; }}'
            return f' if (m_memSizeAndFlags) hk_tm->deallocateChunk(m_c{o}, m_n{it[2]:x}, {it[3]});'
        s = ''.join(one(it) for it in items if it[0] in ('p', 'n', 'c'))
        return s + ' ' if s else ''
    out = []
    prev = None
    for n, kind in enumerate(chain):
        name = f'{tag}_b{n}'
        base = f' : {prev}' if prev else ''
        body = []
        stmts = release(owned.get(n, []))
        if any(it[0] == 'l' for it in owned.get(n, [])) and kind == 'i':
            return None
        if stmts and kind != 'v':
            return None
        if mi and n == 0:                                            # the primary vtable's size: its virtuals
            slots = 2 + (kind == 'i')
            extra = (min(vt for _, vt in mi.values()) - 8) // 4 - slots
            if extra < 0:
                return None
            body += [f'virtual void hk_p{v}();' for v in range(extra)]
        if kind == 'x':
            body.append(f'virtual ~{name}();')
        elif n == 0:
            body.append(f'virtual ~{name}() {{{stmts}}}' if kind == 'v' else 'virtual void hk_v();')
        elif kind == 'v':
            body.append(f'virtual ~{name}() {{{stmts}}}')
        if sized and n == mem:
            body.append('u16 m_memSizeAndFlags; short m_referenceCount;')
        own = members(owned.get(n, []))
        if own is None:
            return None
        body += own
        if mi and n == len(chain) - 1:                               # the primary base ends at the first secondary
            first = min(mi)
            if pos > first:
                return None
            if pos < first:
                body.append(f'char padp[{first - pos}];')
            pos = max(mi) + 4
        out.append(f'struct {name}{base} {{ {" ".join(body)} }};')
        prev = name
    if not prev:
        return None
    own = members(levels[0])
    if own is None:
        return None
    delete = ''
    if mc is not None:
        delete = (f'void operator delete(void* p) {{ hk_tm->deallocateChunk(p, '
                  f'static_cast<{tag}_b{mem}*>(p)->m_memSizeAndFlags, {mc}); }} ')
    bases = [prev]
    sec = sorted(mi.items())
    for i, (so, (cnt, vt)) in enumerate(sec):                          # secondary bases: vptr-only chains
        size = sec[i + 1][1][1] - vt if i + 1 < len(sec) else 16    # their vtables' sizes in the group
        extra = (size - 16) // 4
        if extra < 0 or size % 4:
            return None
        for j in range(cnt):
            sb = f' : {tag}_s{so:x}_{j - 1}' if j else ''
            virt = ''.join(f' virtual void hk_s{v}();' for v in range(extra)) if j == 0 else ''
            out.append(f'struct {tag}_s{so:x}_{j}{sb} {{ virtual ~{tag}_s{so:x}_{j}() {{}}{virt} }};')
        bases.append(f'{tag}_s{so:x}_{cnt - 1}')
    out.append(f'struct {tag} : {", ".join(bases)} {{ {delete}virtual ~{tag}(); {" ".join(own)} }};')
    out.append(f'{tag}::~{tag}() {{{release(levels[0])}}}')
    sym = f'._ZN{len(tag)}{tag}D{"0" if mc is not None or gdel else "2"}Ev'
    return ('\n'.join(pre + out) + '\n', sym, {it[2] for lv in levels for it in lv if it[0] == 'a' and it[1] not in looped}
            | {('r', n) for n in looped.values()})


def dtor_file(header, bodies, sizes):
    lines = list(header) + ['#include "wkc2.h"', '',
                            'struct hk_thread_memory { void deallocateChunk(void*, int, int) throw(); };',
                            'extern __thread hk_thread_memory* hk_tm;',
                            'struct hk_ref { void release() throw(); };',
                            'struct hk_holder { hk_ref* p; ~hk_holder() { p->release(); } };',
                            'template<class T, int C> struct hk_array {',
                            '    T* m_data;', '    int m_size;', '    int m_capacityAndFlags;',
                            '    ~hk_array() {',
                            '        if ((m_capacityAndFlags & 0x80000000) == 0)',
                            '            hk_tm->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), C);',
                            '    }', '};']
    lines += [f'struct hk_e{n} {{ char b[{n}]; }};' for n in sorted(s for s in sizes if isinstance(s, int))]
    if any(not isinstance(s, int) for s in sizes):                 # arrays whose elements release a pointer
        for f, n in (('0', 'm_size'), ('1', 'n')):
            lines += [f'template<class T, int C> struct hk_oarr{f} {{',
                      '    T* m_data;', '    int m_size;', '    int m_capacityAndFlags;',
                      '    ~hk_oarr' + f + '() {',
                      '        int n = m_size;' if f == '1' else '',
                      f'        for (int i = 0; i < {n}; i++)', '            m_data[i].~T();',
                      '        if ((m_capacityAndFlags & 0x80000000) == 0)',
                      '            hk_tm->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), C);',
                      '    }', '};']
    lines += [f'struct hk_r{n[1]} {{ hk_ref* p;{f" char b[{n[1] - 4}];" if n[1] > 4 else ""} ~hk_r{n[1]}() {{ p->release(); }} }};'
              for n in sorted(s for s in sizes if not isinstance(s, int))] + ['']
    lines += bodies
    return '\n'.join(lines) + '\n'


CHAINS = [c for n in range(1, 6) for c in (''.join(x) for x in __import__('itertools').product('vi', repeat=n))
          if c[0] == 'v']
CHAINS += ['x' + ''.join(x) for n in range(0, 4) for x in __import__('itertools').product('vi', repeat=n)]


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
    if SYMBOLS.exists():
        matched -= {int(l.split()[0], 16) for l in SYMBOLS.read_text().splitlines() if l and not l.startswith('#')}
    texts, info = {}, {}
    # Destructors: a0's vtable, hkArray members freed, base vtables, maybe
    # operator delete (dtor_shape), as C++ classes over every base chain.
    arity = arity_finder(orig, functions)
    lift.GUARDS = False
    dinfo = {}
    for address, size in sorted(functions.items()):
        if address in matched or size > MAX_BYTES:                     # game code too
            continue
        words = struct.unpack(f'>{size // 4}I', orig.read(address, size))
        if not any(w >> 26 == 36 and w & 0xFFFF == 0 for w in words):
            continue                                                  # no store at offset 0 (a vtable)
        try:
            result = lift.lift(address, words, arity)
        except Exception:
            result = None
        if result is None:
            continue
        shape = dtor_shape(result[1])
        if shape is None:
            continue
        unit = unit_of(address)
        loops = any(it[0] == 'l' for lv in shape[0] for it in lv)
        sized = shape[1] is not None or any(it[0] == 'c' for lv in shape[0] for it in lv)
        for chain, mem, lf in ((c, m, f) for c in CHAINS for m in range(len(c) if sized else 1)
                               for f in range(2 if loops else 1)):
            src = dtor_source(address, shape, chain, mem, lf)
            if src is None:
                continue
            body, sym, sizes = src
            name = f'd{address:08x}_{chain}_{mem}_{lf}'
            texts[name] = dtor_file([], [body], sizes)
            dinfo[name] = (address, unit, body, sym, sizes)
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
    flags = {name: flags_of((info.get(name) or dinfo[name])[1]) for name in texts}
    compiled = compile_texts(texts, flags)
    found = {}
    dfound = {}
    for name, result in compiled.items():
        if name in dinfo:
            address, _, _, sym, _ = dinfo[name]
            if isinstance(result, str) or address in dfound:
                continue
            obj = Object(result)
            for osym, section, start, size in obj.functions():
                if osym == sym:
                    ours = obj.section_bytes(section)[start:start + size]
                    if compare(ours, orig.read(address, functions[address]), reloc_masks(obj, section, start, size))[1]:
                        dfound[address] = dinfo[name]
            continue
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
    dunits, symbols = {}, ['# Generated by tools/hkgen.py: address and compiled symbol of Havok',
                           '# destructors written as C++ classes with hkArray members.']
    for address, (_, unit, body, sym, sizes) in sorted(dfound.items()):
        dunits.setdefault(unit, []).append((body, sizes))
        symbols.append(f'{address:08x} {sym}')
    if dunits:
        HK.mkdir(parents=True, exist_ok=True)
    for unit, items in dunits.items():
        header = [f'// Generated by tools/hkgen.py: destructors of unit {unit} with hkArray',
                  '// members, as C++ classes (names are placeholders).']
        text = dtor_file(header, [b for b, _ in items], set().union(*(z for _, z in items)))
        (HK / f'{short_name(unit)}_dtor.cpp').write_text(text, encoding='utf-8', newline='\n')
    SYMBOLS.write_text('\n'.join(symbols) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(set(i[0] for i in info.values()))} candidates, {len(info)} variants: {len(found)} match')
    print(f'{len({d[0] for d in dinfo.values()})} destructors, {len(dinfo)} variants: {len(dfound)} match')


if __name__ == '__main__':
    main()
