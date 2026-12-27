"""Havok reflection files as real C++ (src/hkrefl/): the static initializers
that construct a file's hkClass objects and hkTypeInfos.

The compiler makes such a function (`__static_initialization_and_destruction_0
(int, int)`) from global objects with constructors:

    const hkClass XClass("X", &ParentClass, sizeof(X), ..., members, n, ...);
    const hkTypeInfo XTypeInfo("X", finish, cleanup, getVtable());

This tool reads the constructor arguments out of the original function (a
symbolic walk of its straight-line code), writes that source back and keeps
what matches exactly. Two things decide the match:
- -fno-section-anchors: each global has a TOC slot of its own;
- getVtable() runs the placement-new'd class's constructor on a local buffer;
  the number of inheritance levels decides registers (LEVELS are tried).

Every file's function has the same symbol, so config/symbols.txt maps it as
`<address> <source path>:<symbol>`.

    python3 tools/hkrefl.py [--dry] [-v] [hex addresses]
"""
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import compare, compile_texts, reloc_masks
from common import OPD, ROOT, Object, Original, load_functions

FLAGS = '-O2 -fno-strict-aliasing -fno-exceptions -fno-section-anchors'
SYMBOL = '._Z41__static_initialization_and_destruction_0ii'
OUT = ROOT / 'src' / 'hkrefl'
HKCLASS = (0xc92cd0, 0x1057184)          # hkClass::hkClass and a linker stub to it
STUB = 0x1057184


# The attribute objects' source order, where address order is not it (found by trying permutations;
# numbers count the attributes in the order of their first store).
ORDERS = {
    0xf25cd8: (2, 0, 1), 0xf25eb4: (0, 3, 1, 2), 0xf25508: (1, 3, 4, 0, 8, 2, 5, 6, 11, 9, 10, 7, 12, 13),
    0xef5b98: (0, 1, 4, 2, 5, 3, 6, 9, 10, 8, 12, 11, 7, 13, 14)}
FLAG0 = 'hkFinishLoadedObjectFlag() : m_finishing(0) {}'


class Fail(Exception):
    pass


MEMBER = 'struct hkMember { const char* m_name; const void* m_class; const void* m_enum; u8 m_type, m_subtype; short m_cArraySize; u16 m_flags, m_offset; const void* m_attributes; };'


def walk(o, a, size, toc):
    """The events of the initializer: ('class', args) and ('info', slot, {offset: value}),
    values as ('g', address, offset) | ('c', n) | ('vt', stores) | ('load', value, offset)."""
    w = struct.unpack('>%dI' % (size // 4), o.read(a, size))
    r = {1: ('sp', 0), 2: ('toc', 0), 3: ('p', 0), 4: ('p', 1)}
    stack, events, infos, local, frame, ctors, fr = {}, [], {}, {}, 0, [], {}
    s16 = lambda x: (x & 0xffff ^ 0x8000) - 0x8000
    def add(v, k):
        if v is None: raise Fail('unknown base')
        if v[0] == 'c': return ('c', v[1] + k)
        if v[0] == 'g': return ('g', v[1], v[2] + k)
        if v[0] in ('sp', 'toc'): return (v[0], v[1] + k)
        raise Fail('add to %s' % v[0])
    def load(v):
        if v is None: return None
        if v[0] == 'toc': return ('g', struct.unpack('>I', o.read(toc + v[1], 4))[0], 0)
        if v[0] == 'sp':
            if v[1] in local or ctors:
                return ('vt', {k: y for k, y in local.items() if k >= v[1]}, v[1], tuple(ctors))
            return None
        if v[0] == 'g': return ('load', v)
        raise Fail('load')
    def store(v, x, n):
        if v[0] == 'sp':
            if v[1] >= 160 and n == 4 and v[1] < frame: local[v[1]] = x
            else: stack[v[1]] = x
        elif v[0] == 'g':
            if v[1] not in infos: infos[v[1]] = {}; events.append(('info', v[1], infos[v[1]]))
            infos[v[1]][v[2]] = x
        else: raise Fail('store')
    for i, x in enumerate(w):
        op, d, b = x >> 26, x >> 21 & 31, x >> 16 & 31
        if op in (36, 38, 44) and r.get(d) == ('p', 0): r[d] = ('c', 1)      # inside `if (initialize == 1)`
        if op == 14 and d == 1: pass                 # epilogue
        elif op == 14: r[d] = add(r.get(b), s16(x)) if b else ('c', s16(x))
        elif op == 15: r[d] = ('c', s16(x) << 16) if b == 0 else add(r[b], s16(x) << 16)
        elif op == 24: r[b] = r[d] if x & 0xffff == 0 else (('c', r[d][1] | x & 0xffff) if r[d] and r[d][0] == 'c' else None)
        elif op == 32: r[d] = load(add(r.get(b), s16(x)))
        elif op in (38, 44): store(add(r.get(b), s16(x)), ('h' if op == 44 else 'b', r[d][1]) if r.get(d) and r[d][0] == 'c' else None, 4)
        elif op == 48 and b == 2: fr[d] = ('f', struct.unpack('>f', o.read(toc + s16(x), 4))[0])
        elif op == 52: store(add(r.get(b), s16(x)), fr.get(d), 4)
        elif op == 21 and x & 0xffff == 0x0036: r[b] = r[d]            # & ~15 of an aligned address
        elif op == 36: store(add(r.get(b), s16(x)), r.get(d), 4)
        elif op == 62 and x & 3 == 0: store(add(r.get(b), s16(x & ~3)), r.get(d), 8)
        elif op == 62 and x & 3 == 1: frame = -s16(x & ~3)
        elif op == 58: r[d] = r[2] if d == 2 else None
        elif op == 30 and x & 0xffff == 0x20: r[b] = r[d]
        elif op == 31 and x >> 1 & 0x3ff == 444 and d == x >> 11 & 31: r[b] = r[d]
        elif op == 31 and x >> 1 & 0x3ff == 444 and False: pass
        elif op == 31 and x >> 1 & 0x3ff in (0, 339, 467): pass
        elif op == 31 and x & 0xfc0007fe == 0x7c0002a6: pass
        elif op in (11, 16, 19, 27): pass
        elif x == 0x60000000: pass
        elif op == 18 and x & 1:
            t = a + 4 * i + (((x & 0x3fffffc) ^ 0x2000000) - 0x2000000)
            if t not in HKCLASS:
                if r.get(3) and r[3][0] == 'sp' and r[3][1] >= 160 and r.get(4) == ('c', 0):
                    ctors.append((t, r[3][1]))
                    for k in range(3, 13): r[k] = None
                    r[0] = None
                    continue
                raise Fail('call %x' % t)
            args = [r.get(k) for k in range(3, 11)] + [stack.get(112 + 8 * k) for k in range(6)]
            if any(z is None for z in args): raise Fail('argument unknown %s at %d' % ([z is None for z in args], i))
            events.append(('class', args, t))
            for k in range(0, 13): r[k] = None if k not in (1, 2) else r[k]
        else: raise Fail('op %x at %d' % (x, i))
    return events, frame


def cstring(o, a):
    b = o.read(a, 80).split(b'\0')[0]
    s = b.decode('ascii')
    if not re.fullmatch(r'[A-Za-z_][\w:]*', s): raise Fail('name %r' % s)
    return s


PRELUDE = '''#include "wkc2.h"
// The part of Havok's reflection headers these files need.
class hkFinishLoadedObjectFlag { public: @FLAG int m_finishing; };
inline void* operator new(unsigned int, void* p) { return p; }
struct hkClass {
    u32 m_words[12];
    hkClass(const char* name, const hkClass* parent, int objectSize, const hkClass** interfaces, int numInterfaces,
            const void* enums, int numEnums, const void* members, int numMembers, const void* defaults,
            const void* attributes, u32 flags, u32 version) __asm__("fn_%s");
};
struct hkTypeInfo {
    const char* m_typeName;
    void (*m_finishLoadedObjectFunction)(void*, int);
    void (*m_cleanupLoadedObjectFunction)(void*);
    const void* m_vtable;
    hkTypeInfo(const char* name, void (*finish)(void*, int), void (*cleanup)(void*), const void* vtable)
        : m_typeName(name), m_finishLoadedObjectFunction(finish), m_cleanupLoadedObjectFunction(cleanup), m_vtable(vtable) {}
};
struct stub_Array { void* m_data; int m_size; int m_capacityAndFlags; stub_Array() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {} };
struct stub_SmallArray { void* m_data; u16 m_size; u16 m_capacityAndFlags; stub_SmallArray() : m_data(0), m_size(0), m_capacityAndFlags(0x8000) {} };
struct stub_BaseObject { stub_BaseObject() {} virtual void k(); virtual ~stub_BaseObject() {} };
struct stub_Referenced : stub_BaseObject { u16 m_memSizeAndFlags, m_referenceCount; stub_Referenced(hkFinishLoadedObjectFlag f) {} virtual ~stub_Referenced() {} };
'''


def object_class(C, size, loc, ctors, level, opts):
    """The class getVtable() constructs: loc is what its constructor stores."""
    if ctors and not loc:                       # its own constructor is out of line
        return 'struct %s : stub_Referenced { char pad[%d]; %s(hkFinishLoadedObjectFlag f) __asm__("fn_%08x"); virtual void k(); };' % (C, max(1, size - 8), C, ctors[0][0])
    if loc.get(0, (0,))[0] != 'g': raise Fail('no vptr %r' % loc)
    root = 'stub_Referenced'
    fields, vtab = {}, {}
    for z, y in sorted(loc.items()):
        if z == 0: continue
        if y is None: raise Fail('member value')
        (vtab if y[0] == 'g' else fields)[z] = y
    n = level + 1                               # classes: C_0 .. C_level-1, C
    cls = [C + '_%d' % q for q in range(level)] + [C]
    at_f, at_v = min(opts.get('fields', 0), level), min(opts.get('second', 0), level)
    decl, bases, inits, stm, out = [[] for _ in cls], [[] for _ in cls], [[] for _ in cls], [[] for _ in cls], []
    pos = 8
    member = [c for c in ctors if c[1]]         # (function, offset): an aligned member's constructor
    ctors = [c[0] for c in ctors if not c[1]]
    if member and len(member) > 1: raise Fail('several member constructors')
    if ctors:                                   # an out-of-line base constructor
        base_size = min(list(vtab) + list(fields) or [size - 4])
        out.append('struct %s_r : stub_Referenced { char pad[%d]; %s_r(hkFinishLoadedObjectFlag f) __asm__("fn_%08x"); };' % (C, base_size - 8, C, ctors[0]))
        root, pos = C + '_r', base_size
    slots, grown = 0, [0]
    def pad(q, z):
        nonlocal pos
        if z > pos: decl[q].append('char pad_%x[%d];' % (pos, z - pos)); pos = z
    items = sorted([(z, 'f', y) for z, y in fields.items()] + [(z, 'v', y) for z, y in vtab.items()])
    k = 0
    seconds = [(z, y[2]) for z, t, y in items if t == 'v' and y[1] == loc[0][1]]
    chain = at_v                                # several bases (hkpCollisionFilter): a gap starts a new level
    while k < len(items):
        z, t, y = items[k]; k += 1
        if t == 'v' and y[1] == loc[0][1] and len(seconds) > 1:
            j = seconds.index((z, y[2]))
            if pos < z:
                if chain >= level: raise Fail('second base needs a level')
                pad(chain, z); chain += 1
            nv = (seconds[j + 1][1] - y[2] - 8) // 4 - 2 if j + 1 < len(seconds) else 1
            bases[chain].append('%s_i%d' % (C, j)); pos = z + 4
            out.append('struct %s_i%d { %s virtual ~%s_i%d() {} };' % (C, j, ' '.join('virtual void i%d_%d();' % (j, v) for v in range(nv)), C, j))
            if j == 0: slots = (y[2] - 8) // 4 - 3
            continue
        if t == 'f' and z == 12 and not ctors:  # hkpShape::m_type: declared first, set in a derived class
            decl[0].append('u32 m_8; int m_type;'); pos = 16
            stm[at_f].append('m_type = %d;' % y[1])
            for q in range(level):
                if opts.get('types', 0) >> q & 1: stm[q].insert(0, 'm_type = %d;' % (61 + q))
        elif t == 'v' and y[1] == loc[0][1]:    # a second base
            q = at_v
            if q == 0 or pos == z: pass
            if pos < z: pad(max(q - 1, 0) if q else 0, z)
            if q == 0:
                if z > 8: raise Fail('second base needs a level')
            bases[q].append(C + '_i'); pos = z + 4
            out.append('struct %s_i { virtual void i(); virtual ~%s_i() {} };' % (C, C))
            decl[q].append('virtual void i();')
            slots = (y[2] - 8) // 4 - 4
        elif t == 'v':
            pad(at_v, z)
            if y[2]: raise Fail('member vtable offset')
            nx = [i for i in items[k:] if i[1] == 'v' and i[2][1] == y[1]]
            if len(nx) == 1:                    # a member with two bases
                items.remove(nx[0]); w = nx[0][0] - z
                nv = nx[0][2][2] // 4 - 4
                M = '%s_m%x' % (C, z)
                out.append('struct %s_a { %s_a() {} %s virtual ~%s_a() {} %s };' % (M, M, ' '.join('virtual void a%d();' % j for j in range(nv)), M, 'char pad[%d];' % (w - 4) if w > 4 else ''))
                out.append('struct %s_b { %s_b() {} virtual void b(); virtual ~%s_b() {} };' % (M, M, M))
                out.append('struct %s : %s_a, %s_b { %s() {} virtual void a0(); };' % (M, M, M, M))
                decl[at_v].append('%s m_%x;' % (M, z)); pos = z + w + 4
                continue
            out.append('struct %s_m%x { %s_m%x() {} virtual void m(); virtual ~%s_m%x() {} };' % ((C, z) * 3))
            decl[at_v].append('%s_m%x m_%x;' % (C, z, z)); pos = z + 4
        else:
            q = min(opts.get('inner', level), level)
            if len(items) - k < opts.get('last', 0) * 3: q = level
            rest = dict((i[0], i[2]) for i in items[k:k + 2])
            if y == ('c', 0) and rest.get(z + 4) == ('c', 0) and rest.get(z + 8) == ('c', -0x80000000):
                pad(q, z); decl[q].append('stub_Array m_%x;' % z); pos = z + 12; k += 2
            elif y == ('c', 0) and rest.get(z + 4) == ('h', 0) and rest.get(z + 6) == ('h', -0x8000):
                pad(q, z); decl[q].append('stub_SmallArray m_%x;' % z); pos = z + 8; k += 2
            elif y[0] in 'chb':
                pad(q, z); decl[q].append('%s m_%x;' % ({'c': 'int', 'h': 's16', 'b': 'char'}[y[0]], z)); stm[q].append('m_%x = %d;' % (z, y[1])); pos = z + {'c': 4, 'h': 2, 'b': 1}[y[0]]
            else: raise Fail('member %r' % (y,))
    if member:
        fn, z = member[0]
        out.append('struct %s_c { __vector float m_q; %s_c(hkFinishLoadedObjectFlag f) __asm__("fn_%08x"); };' % (C, C, fn))
        q = min(opts.get('inner', level), level)
        pad(q, z); decl[q].append('%s_c m_c;' % C); pos = z + 16
    if size > pos: decl[-1].append('char pad_%x[%d];' % (pos, size - pos))
    prev = root
    for q, c in enumerate(cls):
        if q == level: decl[q].append('virtual void k();' + ''.join(' virtual void k%d();' % j for j in range(slots)))
        out.append('struct %s : %s { %s %s(hkFinishLoadedObjectFlag f) : %s(f) {%s} };' % (c, ', '.join([prev] + bases[q]), ' '.join(decl[q]), c, prev + ('(f), m_c' if member and q == min(opts.get('inner', level), level) else ''), ' '.join(stm[q])))
        prev = c
    return '\n'.join(out)


def source(o, events, level, opts):
    """The C++ file for the events; level: inheritance levels above hkReferencedObject."""
    names, body, seen = {}, [], set()
    n = [0]
    tail = []
    def uniq(base):
        while base in seen: base += '_'
        seen.add(base); return base
    def sym(v, kind):
        """name for a global address used as `kind`"""
        if v[0] == 'c':
            if v[1]: raise Fail('constant %s' % kind)
            return '0'
        if v[0] != 'g' or v[2]: raise Fail('%s is %r' % (kind, v))
        a = v[1]
        if a not in names:
            if kind == 'parent': names[a] = uniq('parent_%x' % a); body.append('extern const hkClass %s;' % names[a])
            elif kind in ('members', 'enums', 'defaults', 'attributes', 'interfaces'):
                names[a] = uniq('%s_%x' % (kind, a))
                body.append('static const int %s[4] = {1, 2, 3, 4};' % names[a])
            else: raise Fail(kind)
        return names[a]
    def cls_name(v):
        if v[0] != 'g': raise Fail('name')
        return cstring(o, v[1])
    sizes = {}
    ctor = 'c92cd0'
    if opts.get('order'):                       # attributes in the order found by a search, else by address
        at = [i for i, e in enumerate(events) if e[0] == 'info' and all(y and y[0] in ('f', 'c', 'b', 'load') for y in e[2].values())]
        p = [at[i] for i in opts['order']] if isinstance(opts['order'], tuple) else sorted(at, key=lambda i: events[i][1])
        events = list(events)
        for i, e in zip(at, [events[i] for i in p]): events[i] = e
    for k, e in enumerate(events):
        if e[0] == 'class':
            A = e[1]
            if e[2] == STUB: ctor = '1057184'
            nm = cls_name(A[1])
            if A[0][0] != 'g': raise Fail('this')
            pre = {}
            parent = sym(A[2], 'parent')
            if not re.match('0|&', parent): parent = '&' + parent
            ifs = sym(A[4], 'interfaces'); en = sym(A[6], 'enums') if A[6][0] == 'g' else '0'
            mem, defs, att = sym(A[8], 'members'), sym(A[10], 'defaults'), sym(A[11], 'attributes')
            if ifs != '0': ifs = '(const hkClass**)' + ifs
            c = [A[3], A[5], A[7], A[9], A[12], A[13]]
            if any(x[0] != 'c' for x in c): raise Fail('counts')
            sizes[A[1][1]] = c[0][1]
            v = uniq(nm.replace('::', '_') + 'Class'); names[A[0][1]] = v
            body.append('extern const hkClass %s;\nconst hkClass %s("%s", %s, %d, %s, %d, %s, %d, %s, %d, %s, %s, %d, %d);' % (
                v, v, nm, parent, c[0][1], ifs, c[1][1], en, c[2][1], mem, c[3][1], defs, att, c[4][1] & 0xffffffff, c[5][1] & 0xffffffff))
        else:
            st = e[2]
            if all(y and y[0] == 'load' for y in st.values()):       # members whose enum or class is loaded
                if any(y[1][0] != 'g' or y[1][2] for y in st.values()): raise Fail('data')
                if any(z % 24 not in (0, 4, 8, 20) for z in st): raise Fail('member offsets %s' % sorted(st))
                v = names[e[1]] = uniq('data_%x' % e[1])
                if 'hkMember' not in seen: seen.add('hkMember'); body.append(MEMBER)
                rows = [['0', '0', '0', '1', '0', '0', '0', '4', '0'] for _ in range(max(st) // 24 + 1)]
                for z, y in sorted(st.items()):
                    g = 'g_%x' % y[1][1]
                    if g not in seen: seen.add(g); body.append('extern const void* %s;' % g)
                    rows[z // 24][{0: 0, 4: 1, 8: 2, 20: 8}[z % 24]] = ('(const char*)' if z % 24 == 0 else '') + g
                body.append('static const hkMember %s[] = {%s};' % (v, ', '.join('{%s}' % ', '.join(q) for q in rows)))
                continue
            if e[1] < 0x1550000 and all(y and y[0] == 'b' for y in st.values()):         # an attribute with hkBool members
                v = names[e[1]] = uniq('data_%x' % e[1])
                if 'hkFlag' not in seen: seen.add('hkFlag'); body.append('struct hkFlag { char m_b; hkFlag(bool b) : m_b(b) {} };')
                f, z = [], 0
                while z <= max(st):
                    if z in st: f.append(('hkFlag m_%x;' % z, 'hkFlag(%s)' % ('true' if st[z][1] else 'false'))); z += 1
                    elif z % 4: f.append(('char m_%x;' % z, '0')); z += 1
                    else: f.append(('int m_%x;' % z, '1')); z += 4
                body.append('static struct { %s } %s = { %s };' % (' '.join(q[0] for q in f), v, ', '.join(q[1] for q in f)))
                continue
            if e[1] >= 0x1550000 and all(y and y[0] in 'fcb' for y in st.values()):    # an attribute with a constructor
                v = names[e[1]] = uniq('data_%x' % e[1])
                real = any(y[0] == 'f' for y in st.values())
                f = [(z, 'float' if real else 'int' if y[0] == 'c' else 'char', '%.9ef' % y[1] if real else str(y[1])) for z, y in sorted(st.items())]
                body.append('struct T_%s { %s T_%s(%s) : %s {} };\nextern T_%s %s;\nT_%s %s(%s);' % (v, ' '.join('%s m_%x;' % (c, z) for z, c, y in f), v,
                    ', '.join('%s a%x' % (c, z) for z, c, y in f), ', '.join('m_%x(a%x)' % (z, z) for z, c, y in f), v, v, v, v, ', '.join(y for z, c, y in f)))
                continue
            if set(st) != {0, 4, 8, 12}: raise Fail('info stores %s' % sorted(st))
            nm = cls_name(st[0]); C = 'stub_' + nm.replace('::', '_')
            size = sizes.get(st[0][1], 32)
            v = uniq(nm.replace('::', '_') + 'TypeInfo')
            if st[12][0] == 'vt':
                loc = {z - st[12][2]: y for z, y in st[12][1].items() if z - st[12][2] < max(size, 8)}
                body.append(object_class(C, size, loc, [(t, at - st[12][2]) for t, at in st[12][3] if 0 <= at - st[12][2] < max(size, 8)], level, opts))
                vt = 'getVtable_%s()' % C
                F = '(f)'
            else:
                if st[12] != ('c', 0): raise Fail('vtable %r' % (st[12],))
                body.append('struct %s { char pad[%d]; %s(hkFinishLoadedObjectFlag f) {} ~%s() {} };' % (C, size, C, C))
                vt = '0'
            fin = cln = '0'
            if st[4] != ('c', 0):
                fin = 'stub_finish_' + C[5:]
                body.append('%svoid %s(void* p, int finishing)\n{\n    hkFinishLoadedObjectFlag f;\n    f.m_finishing = finishing;\n    new (p) %s(f);\n}' % (opts.get('static', ''), fin, C))
            if st[8] != ('c', 0):
                cln = 'stub_cleanup_' + C[5:]
                body.append('%svoid %s(void* p) { ((%s*)p)->~%s(); }' % (opts.get('static', ''), cln, C, C))
            if vt != '0':
                body.append('static inline const void* getVtable_%s()\n{\n    union { void* ptr __attribute__((aligned(16))); char buf[sizeof(%s)]; } u;\n'
                            '    hkFinishLoadedObjectFlag f;\n    new (u.buf) %s(f);\n    return u.ptr;\n}' % (C, C, C))
            body.append('extern const hkTypeInfo %s;\nconst hkTypeInfo %s("%s", %s, %s, %s);' % (v, v, nm, fin, cln, vt))
    return '// Generated by tools/hkrefl.py: a Havok reflection file.\n' + (PRELUDE % ctor.rjust(8, '0')).replace('@FLAG', opts.get('flag', '')) + '\n'.join(body) + '\n'


def main():
    o, fs = Original(), load_functions()
    dry, verbose = '--dry' in sys.argv, '-v' in sys.argv
    only = {int(x, 16) for x in sys.argv[1:] if re.fullmatch(r'[0-9a-f]{6,8}', x)}
    b = o.read(*OPD)
    tocs = dict(struct.unpack_from('>II', b, i) for i in range(0, len(b) - 7, 8))
    log = ROOT / 'build' / 'm_base.txt'
    matched = {int(x, 16) for x in log.read_text().split()} if log.exists() else set()
    sp = ROOT / 'config' / 'symbols.txt'
    symbols = sp.read_text()
    mine = {int(m, 16) for m in re.findall(r'^([0-9a-f]{8}) src/hkrefl/', symbols, re.M)}
    todo, kept, why, order = {}, {}, {}, []
    import bisect
    starts = sorted(tocs)
    for a, s in sorted(fs.items()):
        if only and a not in only or a < 0xbd0000 or a in matched and a not in mine and not only: continue
        if not 60 <= s <= 4000: continue
        h = struct.unpack('>24I', o.read(a, 96)) if s >= 96 else struct.unpack('>15I', o.read(a, 60))
        if 0x2f830001 not in h[:6] or 0x6000ffff not in h and 0x6c80ffff not in h: continue
        order.append(a)
        toc = tocs.get(a)
        if toc is None: k = bisect.bisect(starts, a); toc = tocs[starts[min(k, len(starts) - 1)]]
        try:
            ev, frame = walk(o, a, s, toc)
            todo[a] = ev
        except Fail as e: why[a] = str(e)
        except Fail as e: why[a] = str(e)
        except (KeyError, TypeError, UnicodeDecodeError, ValueError) as e: why[a] = repr(e)
    best, hit = {}, {}
    for stage in range(3):                      # the cheap variants first
        texts = {}
        for a, ev in todo.items():
            if a in hit: continue
            vts = [e[2][12] for e in ev if e[0] == 'info' and (e[2].get(12) or (0,))[0] == 'vt']
            multi, typed = any(len(v[1]) > 1 for v in vts), any(v[2] + 12 in v[1] for v in vts)
            for level in range(5):
                if stage < 2:
                    opts = [dict(static=st, flag=fl) for st in ('', 'static ') for fl in ('', FLAG0)] + [dict(order=ORDERS.get(a, 1), flag=fl) for fl in ('', FLAG0)] if stage == 0 else \
                           [dict(fields=f, second=v, flag=fl) for f in range(level + 1) for v in range(level + 1) for fl in ('', FLAG0)] * bool(multi) + [dict(inner=f, last=n, flag=fl) for f in range(level) for n in range(3 if multi else 1) for fl in ('', FLAG0)]
                else: opts = [dict(fields=level, second=v, types=k) for k in range(1, 1 << level) for v in range(level + 1)] if typed else []
                for q in opts:
                    try: texts[(a, level, *sorted(q.items()))] = source(o, ev, level, q)
                    except (Fail, TypeError, KeyError) as e: why[a] = str(e)
        res = compile_texts(texts, FLAGS.split())
        for k, r in res.items():
            a = k[0]
            if isinstance(r, str): why.setdefault(a, r[:300]); continue
            ob = Object(r)
            for name, sec, st, size in ob.functions():
                if name == SYMBOL:
                    f, ex = compare(ob.section_bytes(sec)[st:st + size], o.read(a, fs[a]), reloc_masks(ob, sec, st, size))
                    if f > best.get(a, (-1,))[0]: best[a] = (f, k); kept[a] = texts[k]
                    if ex and a not in hit: hit[a] = k; kept[a] = texts[k]
    print('%d initializers, %d written, %d match' % (len(order), len(best), len(hit)))
    if verbose:
        for a in order: print('%08x %4d %s' % (a, fs[a], 'MATCH' if a in hit else '%.1f%% %s' % best[a] if a in best else why.get(a)))
    d = ROOT / 'build' / 'try' / 'refl'; d.mkdir(parents=True, exist_ok=True)
    for a in best: (d / ('%08x.cpp' % a)).write_text(kept[a] + '// as %s %08x\n// flags: %s\n' % (SYMBOL, a, FLAGS))
    if dry: return
    OUT.mkdir(exist_ok=True)
    lines = [l for l in symbols.splitlines() if not re.match(r'[0-9a-f]{8} src/hkrefl/', l) or int(l[:8], 16) not in hit]
    for a, k in sorted(hit.items()):
        (OUT / ('refl_%08x.cpp' % a)).write_text(kept[a], newline='\n')
        lines.append('%08x src/hkrefl/refl_%08x.cpp:%s' % (a, a, SYMBOL))
    sp.write_text('\n'.join(lines) + '\n', newline='\n')
    fp = ROOT / 'config' / 'flags.txt'; ft = fp.read_text(); line = 'src/hkrefl/*.cpp ' + FLAGS
    if line not in ft: fp.write_text(ft.rstrip('\n') + '\n# Havok reflection files (tools/hkrefl.py).\n' + line + '\n', newline='\n')


if __name__ == '__main__':
    main()
