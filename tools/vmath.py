"""The inline vector maths functions the game was built with (dot products,
square roots, division, sine and cosine of the simdmath and vectormath kind,
and Havok's), found again in the vector instructions of a function: the lifter
writes a call to a helper of include/wkc2_vmath.h in place of the operations
it stands for (VEC_LIB in tools/lift.py, form `vec_lib` in tools/forms.py).

An operand is any object with a `node`: (operation, operand...) or None for
a leaf. Constants are ('0',), ('K', hex word) for four equal words, ('M', 16
bytes in hex) and ('I', n) for vspltisw.

A pattern is a list of definitions `name = operation(...)`, the last one the
result; names defined nowhere are the arguments. sldN(x) with one operand
is vec_sld(x, x, N)."""
import re
from collections import Counter, defaultdict

COMMUTE = {'add', 'and', 'or', 'xor', 'max', 'min', 'cmpeq', 'cmpequw', 'adduwm', 'nor'}

PATTERNS = {
    'dot3': ('a b', '''r = madd(sld8(a), sld8(b), madd(sld4(a), sld4(b), madd(a, b, 0)))'''),
    'dot4': ('a b', '''m = madd(sld4(a), sld4(b), madd(a, b, 0))
        r = add(sld8(m), m)'''),
    'cross3': ('a b', '''r = nmsub(perm(a, a, M08090a0b00010203040506070c0d0e0f), perm(b, b, M0405060708090a0b000102030c0d0e0f), madd(perm(a, a, M0405060708090a0b000102030c0d0e0f), perm(b, b, M08090a0b00010203040506070c0d0e0f), 0))'''),
    'sqrtf4': ('x', '''y = rsqrte(x)
        yx = madd(y, x, 0)
        r = sel(madd(nmsub(y, yx, K3f800000), madd(yx, K3f000000, 0), yx), x, or(cmpeq(x, 0), cmpeq(y, 0)))'''),
    'rsqrtf4': ('x', '''y = rsqrte(x)
        y1 = madd(nmsub(y, madd(y, x, 0), K3f800000), madd(y, K3f000000, 0), y)
        r = sel(y, y1, cmpeq(y1, y1))'''),
    'divf4': ('a b', '''y = re(b)
        q = madd(a, y, NEG0)
        q1 = madd(nmsub(b, y, K3f800000), q, q)
        r = sel(q, q1, cmpeq(q1, q1))'''),
    'sinf4_of': ('x', '''xl0 = madd(x, K3f22f983, 0)
        sign = slw(I-1, I-1)
        q = ctsxs0(add(xl0, sel(K3f000000, xl0, sign)))
        qf = cfsx0(q)
        xl = nmsub(qf, K33a22169, nmsub(qf, K3fc90fda, x))
        xl2 = madd(xl, xl, 0)
        cx = madd(madd(madd(xl2, Kbab24993, K3d2aa036), xl2, Kbeffffdf), xl2, K3f800000)
        sx = madd(madd(madd(xl2, Kb94c8c6e, K3c088342), xl2, Kbe2aaaa1), madd(xl2, xl, 0), xl)
        os = and(q, I3)
        s = sel(cx, sx, cmpequw(and(os, I1), 0))
        r = sel(xor(sign, s), s, cmpequw(and(os, I2), 0))'''),
    'cosf4_of': ('x', '''xl0 = madd(x, K3f22f983, 0)
        sign = slw(I-1, I-1)
        q = ctsxs0(add(xl0, sel(K3f000000, xl0, sign)))
        qf = cfsx0(q)
        xl = nmsub(qf, K33a22169, nmsub(qf, K3fc90fda, x))
        xl2 = madd(xl, xl, 0)
        cx = madd(madd(madd(xl2, Kbab24993, K3d2aa036), xl2, Kbeffffdf), xl2, K3f800000)
        sx = madd(madd(madd(xl2, Kb94c8c6e, K3c088342), xl2, Kbe2aaaa1), madd(xl2, xl, 0), xl)
        os = and(q, I3)
        oc = adduwm(os, I1)
        c = sel(cx, sx, cmpequw(and(oc, I1), 0))
        r = sel(xor(sign, c), c, cmpequw(and(oc, I2), 0))'''),
    'hk_dot3': ('a b', '''m = madd(a, b, 0)
        r = add(add(m, sld8(m)), sld4(m))'''),
    'hk_rsqrt': ('x', '''y = rsqrte(x)
        r = sel(madd(nmsub(x, madd(y, y, 0), K3f800000), madd(y, K3f000000, 0), y), 0, cmpeq(0, x))'''),
    'hk_rot_inv': ('c0 c1 c2 b', '''h = mrgh(c0, c2)
        l = mrgl(c0, c2)
        r = madd(splat2(b), perm(l, c1, M0001020318191a1b0405060700000000), madd(splat1(b), perm(h, c1, M08090a0b141516170c0d0e0f00000000), madd(splat0(b), mrgh(h, c1), 0)))'''),
    'hk_quat_mul': ('a b', '''r = sel(madd(a, splat3(b), madd(b, splat3(a), cross3(a, b))), sub(madd(a, b, 0), splat0(hk_dot3(a, b))), M000000000000000000000000ffffffff)'''),
    'quat_mul': ('a b', '''qv = madd(splat3(b), a, madd(splat3(a), b, 0))
        q2 = nmsub(perm(a, a, M08090a0b00010203040506070c0d0e0f), perm(b, b, M0405060708090a0b000102030c0d0e0f), madd(perm(a, a, M0405060708090a0b000102030c0d0e0f), perm(b, b, M08090a0b00010203040506070c0d0e0f), qv))
        l = sld12(a)
        s = sld12(b)
        p = madd(a, b, 0)
        xy = madd(l, s, p)
        r = sel(q2, sub(nmsub(l, s, p), sld8(xy)), M000000000000000000000000ffffffff)'''),
    'quat_rotate': ('q d', '''w = splat3(q)
        qv = nmsub(perm(q, q, M08090a0b00010203040506070c0d0e0f), perm(d, d, M0405060708090a0b000102030c0d0e0f), madd(perm(q, q, M0405060708090a0b000102030c0d0e0f), perm(d, d, M08090a0b00010203040506070c0d0e0f), madd(w, d, 0)))
        p = madd(q, d, 0)
        qw = add(sld8(p), madd(sld4(q), sld4(d), p))
        r = nmsub(perm(q, q, M08090a0b00010203040506070c0d0e0f), perm(qv, qv, M0405060708090a0b000102030c0d0e0f), madd(perm(q, q, M0405060708090a0b000102030c0d0e0f), perm(qv, qv, M08090a0b00010203040506070c0d0e0f), madd(w, qv, madd(splat0(qw), q, 0))))'''),
    'mat4_vec': ('c0 c1 c2 c3 b', '''r = add(madd(c2, splat2(b), madd(c0, splat0(b), 0)), madd(c3, splat3(b), madd(c1, splat1(b), 0)))'''),
    'mat4_point': ('c0 c1 c2 c3 b', '''r = add(madd(c2, splat2(b), madd(c0, splat0(b), 0)), add(c3, madd(c1, splat1(b), 0)))'''),
    'mat3_vec': ('c0 c1 c2 b', '''r = madd(c2, splat2(b), madd(c1, splat1(b), madd(c0, splat0(b), 0)))'''),
    'rot_x_1': ('x', '''r = sel(sel(0, cosf4_of(x), M00000000ffffffff0000000000000000), sinf4_of(x), M0000000000000000ffffffff00000000)'''),
    'rot_x_2': ('x', '''r = sel(sel(0, xor(slw(I-1, I-1), sinf4_of(x)), M00000000ffffffff0000000000000000), cosf4_of(x), M0000000000000000ffffffff00000000)'''),
    'rot_y_1': ('x', '''r = sel(sel(0, cosf4_of(x), Mffffffff000000000000000000000000), xor(slw(I-1, I-1), sinf4_of(x)), M0000000000000000ffffffff00000000)'''),
    'rot_y_2': ('x', '''r = sel(sel(0, sinf4_of(x), Mffffffff000000000000000000000000), cosf4_of(x), M0000000000000000ffffffff00000000)'''),
    'rot_z_1': ('x', '''r = sel(sel(0, cosf4_of(x), Mffffffff000000000000000000000000), sinf4_of(x), M00000000ffffffff0000000000000000)'''),
    'rot_z_2': ('x', '''r = sel(sel(0, xor(slw(I-1, I-1), sinf4_of(x)), Mffffffff000000000000000000000000), cosf4_of(x), M00000000ffffffff0000000000000000)'''),
    'quat_rot_x': ('x', '''h = madd(x, K3f000000, 0)
        r = sel(sel(0, sinf4_of(h), Mffffffff000000000000000000000000), cosf4_of(h), M000000000000000000000000ffffffff)'''),
    'quat_rot_y': ('x', '''h = madd(x, K3f000000, 0)
        r = sel(sel(0, sinf4_of(h), M00000000ffffffff0000000000000000), cosf4_of(h), M000000000000000000000000ffffffff)'''),
    'quat_rot_z': ('x', '''h = madd(x, K3f000000, 0)
        r = sel(sel(0, sinf4_of(h), M0000000000000000ffffffff00000000), cosf4_of(h), M000000000000000000000000ffffffff)'''),
    'quat_col0': ('q', '''a = add(q, q)
        w = splat3(q)
        y = perm(q, q, M0405060708090a0b000102030c0d0e0f)
        z = perm(q, q, M08090a0b00010203040506070c0d0e0f)
        y2 = perm(a, a, M0405060708090a0b000102030c0d0e0f)
        z2 = perm(a, a, M08090a0b00010203040506070c0d0e0f)
        t0 = madd(z, a, madd(y2, w, 0))
        t1 = nmsub(z, z2, nmsub(y, y2, K3f800000))
        t2 = nmsub(z2, w, madd(y, a, 0))
        r = sel(sel(t0, t1, Mffffffff000000000000000000000000), t2, M0000000000000000ffffffff00000000)'''),
    'quat_col1': ('q', '''a = add(q, q)
        w = splat3(q)
        y = perm(q, q, M0405060708090a0b000102030c0d0e0f)
        z = perm(q, q, M08090a0b00010203040506070c0d0e0f)
        y2 = perm(a, a, M0405060708090a0b000102030c0d0e0f)
        z2 = perm(a, a, M08090a0b00010203040506070c0d0e0f)
        t0 = madd(z, a, madd(y2, w, 0))
        t1 = nmsub(z, z2, nmsub(y, y2, K3f800000))
        t2 = nmsub(z2, w, madd(y, a, 0))
        r = sel(sel(t1, t2, Mffffffff000000000000000000000000), t0, M0000000000000000ffffffff00000000)'''),
    'quat_col2': ('q', '''a = add(q, q)
        w = splat3(q)
        y = perm(q, q, M0405060708090a0b000102030c0d0e0f)
        z = perm(q, q, M08090a0b00010203040506070c0d0e0f)
        y2 = perm(a, a, M0405060708090a0b000102030c0d0e0f)
        z2 = perm(a, a, M08090a0b00010203040506070c0d0e0f)
        t0 = madd(z, a, madd(y2, w, 0))
        t1 = nmsub(z, z2, nmsub(y, y2, K3f800000))
        t2 = nmsub(z2, w, madd(y, a, 0))
        r = sel(sel(t2, t0, Mffffffff000000000000000000000000), t1, M0000000000000000ffffffff00000000)'''),
    'hk_quat_col0': ('q mx mz', '''a = add(q, q)
        w = splat3(q)
        y = perm(q, q, M0405060708090a0b000102030c0d0e0f)
        z = perm(q, q, M08090a0b00010203040506070c0d0e0f)
        y2 = perm(a, a, M0405060708090a0b000102030c0d0e0f)
        z2 = perm(a, a, M08090a0b00010203040506070c0d0e0f)
        t0 = madd(z, a, madd(y2, w, 0))
        t1 = nmsub(z, z2, nmsub(y, y2, K3f800000))
        t2 = nmsub(z2, w, madd(y, a, 0))
        r = sel(sel(t0, t1, mx), t2, mz)'''),
    'hk_quat_col1': ('q mx mz', '''a = add(q, q)
        w = splat3(q)
        y = perm(q, q, M0405060708090a0b000102030c0d0e0f)
        z = perm(q, q, M08090a0b00010203040506070c0d0e0f)
        y2 = perm(a, a, M0405060708090a0b000102030c0d0e0f)
        z2 = perm(a, a, M08090a0b00010203040506070c0d0e0f)
        t0 = madd(z, a, madd(y2, w, 0))
        t1 = nmsub(z, z2, nmsub(y, y2, K3f800000))
        t2 = nmsub(z2, w, madd(y, a, 0))
        r = sel(sel(t1, t2, mx), t0, mz)'''),
    'hk_quat_col2': ('q mx mz', '''a = add(q, q)
        w = splat3(q)
        y = perm(q, q, M0405060708090a0b000102030c0d0e0f)
        z = perm(q, q, M08090a0b00010203040506070c0d0e0f)
        y2 = perm(a, a, M0405060708090a0b000102030c0d0e0f)
        z2 = perm(a, a, M08090a0b00010203040506070c0d0e0f)
        t0 = madd(z, a, madd(y2, w, 0))
        t1 = nmsub(z, z2, nmsub(y, y2, K3f800000))
        t2 = nmsub(z2, w, madd(y, a, 0))
        r = sel(sel(t2, t0, mx), t1, mz)'''),
    'vm_set_x': ('v w', '''r = sld12(sld4(sld0(v), w))'''),
    'vm_set_y': ('v w', '''r = sld8(sld4(sld4(v), w))'''),
    'vm_set_z': ('v w', '''r = sld4(sld4(sld8(v), w))'''),
    'vm_set_w': ('v w', '''r = sld4(sld12(v), w)'''),
    'hk_quat_rot': ('q d', '''w = splat3(q)
        k = madd(w, w, Kbf000000)
        r1 = madd(w, cross3(q, d), madd(splat0(hk_dot3(q, d)), q, madd(d, k, 0)))
        r = add(r1, r1)'''),
    'hk_rot': ('c0 c1 c2 b', '''r = madd(splat2(b), c2, madd(splat1(b), c1, madd(splat0(b), c0, 0)))'''),
    'hk_transform': ('c0 c1 c2 t b', '''r = madd(splat2(b), c2, madd(splat1(b), c1, madd(splat0(b), c0, t)))'''),
}


def _parse(text):
    """'op(a, op2(b))' as nested tuples; names and constants stay strings."""
    toks = re.findall(r'[\w-]+|[(),]', text)
    pos = 0

    def expr():
        nonlocal pos
        name = toks[pos]
        pos += 1
        if pos < len(toks) and toks[pos] == '(':
            pos += 1
            kids = []
            while toks[pos] != ')':
                if toks[pos] == ',':
                    pos += 1
                    continue
                kids.append(expr())
            pos += 1
            if name.startswith('sld') and len(kids) == 1:
                kids *= 2
            return (name,) + tuple(kids)
        if name == 'NEG0':
            return ('slw', ('I', -1), ('I', -1))
        if name == '0':
            return ('0',)
        if re.fullmatch(r'I-?\d+', name):
            return ('I', int(name[1:]))
        if re.fullmatch(r'K[0-9a-f]{8}', name):
            return ('K', name[1:])
        if re.fullmatch(r'M[0-9a-f]{32}', name):
            return ('M', name[1:])
        return name
    return expr()


PARTS = {'sinf4_of': ('sincosf4', 0), 'cosf4_of': ('sincosf4', 1),
         **{f'rot_{a}_{k + 1}': (f'mat3_rot_{a}', k) for a in 'xyz' for k in (0, 1)}, **{f'quat_col{k}': ('quat_mat3', k) for k in range(3)},
         **{f'hk_quat_col{k}': ('hk_quat_cols', k) for k in range(3)}}       # helpers with two results
HELPERS = [n for n in PATTERNS if n not in PARTS] + sorted({h for h, _ in PARTS.values()}) + ['hk_elem', 'hk_splat', 'hk_float', 'hk_set4', 'vadd_to', 'vsub_to', 'vmul_to', 'hkBool', 'vm_mat4', 'vm_identity', 'vm_copy', 'hk_mat3', 'hk_mat4', 'hk_col', 'hk_mat_mul', 'hk_mat_inv_mul', 'hk_mat_set', 'hk_xform_mul', 'hk_xform_inv_mul', 'hk_quat_mat']

BINARY = {10: 'add', 74: 'sub', 1220: 'xor', 1156: 'or', 1028: 'and', 1092: 'andc', 1034: 'max', 1098: 'min', 140: 'mrgh',
          396: 'mrgl', 198: 'cmpeq', 454: 'cmpge', 710: 'cmpgt', 1284: 'nor', 388: 'slw', 644: 'srw', 900: 'sraw',
          128: 'adduwm', 1152: 'subuwm', 134: 'cmpequw', 646: 'cmpgtuw', 902: 'cmpgtsw'}
UNARY = {330: 'rsqrte', 266: 're', 522: 'rfin', 586: 'rfiz', 650: 'rfip', 714: 'rfim'}
SCALED = {970: 'ctsxs', 842: 'cfsx', 778: 'cfux', 906: 'ctuxs'}


def decode(w):
    """(operation, [operand register, or (value,) for a number]) of a vector instruction; None for a copy or an unknown one."""
    a, b, c, x = (w >> 16) & 31, (w >> 11) & 31, (w >> 6) & 31, w & 0x7FF
    if x == 1220 and a == b:
        return '0', []
    if x == 1156 and a == b:
        return None
    if x == 652:
        return f'splat{a & 3}', [b]
    if x == 908:
        return 'I', [(a - 32 if a & 16 else a,)]
    x6 = w & 63
    if x6 in (46, 47):
        return 'madd' if x6 == 46 else 'nmsub', [a, c, b]
    if x6 in (42, 43):
        return 'sel' if x6 == 42 else 'perm', [a, b, c]
    if x6 == 44:
        return f'sld{c & 15}', [a, b]
    if x in SCALED:
        return SCALED[x] + str(a), [b]
    if x in UNARY:
        return UNARY[x], [b]
    if x in BINARY:
        return BINARY[x], [a, b]
    return None


def literal(node):
    """C text of a constant node."""
    if node[0] == 'K':
        import struct
        f, = struct.unpack('>f', bytes.fromhex(node[1]))
        text = '%.9g' % f
        if struct.pack('>f', float(text)).hex() == node[1] and f == f and abs(f) < 1e38 and (f == 0 or abs(f) > 1e-37):
            text += 'f' if '.' in text or 'e' in text else '.0f'
            return f'(vector float){{{text}, {text}, {text}, {text}}}'
        return f'(vector float){{{", ".join(["0x" + node[1]] * 4)}}}'.replace('float){0x', 'unsigned int){0x', 1)
    b = bytes.fromhex(node[1])
    return '(vector float)((vector unsigned char){' + ', '.join(str(x) for x in b) + '})'


COMPILED = []


def compiled():
    if not COMPILED:
        for name, (args, text) in PATTERNS.items():
            defs = {}
            for line in text.split('\n'):
                left, right = line.split('=', 1)
                defs[left.strip()] = last = _parse(right)
            COMPILED.append((name, args.split(), defs, last))
    return COMPILED


def same(a, b):
    return a is b or a.node is not None and b.node is not None and a.node[0] in ('0', 'K', 'M', 'I') and a.node == b.node


STRICT = False


def _match(p, v, defs, bound):
    """The bindings (dicts) under which operand v is pattern p."""
    if isinstance(p, str):
        if p in bound:
            if same(bound[p], v):
                yield bound
            return
        if p in defs:
            for b in _match(defs[p], v, defs, bound):
                yield {**b, p: v}
            return
        yield {**bound, p: v}
        return
    n = v.node
    if n is None or n[0] != p[0] or len(n) != len(p):
        return
    if p[0] in ('0', 'K', 'M', 'I'):
        if n == p:
            yield bound
        return
    orders = [n[1:]]
    if p[0] in COMMUTE:
        orders.append((n[2], n[1]))
    elif p[0] in ('madd', 'nmsub') and not STRICT:
        orders.append((n[2], n[1], n[3]))
    for kids in orders:
        states = [bound]
        for q, k in zip(p[1:], kids):
            states = [b2 for b in states for b2 in _match(q, k, defs, b)][:8]
            if not states:
                break
        yield from states


def fold(v):
    """(helper, [arguments]) if operand v is one of the PATTERNS, else None."""
    global STRICT
    if v.node is None:
        return None
    for STRICT in (True, False):          # mat3_vec and hk_rot differ in the order of the factors
        for name, args, defs, last in compiled():
            if last[0] != v.node[0]:
                continue
            for b in _match(last, v, defs, {}):
                return name, [b[a] for a in args]
    return None


# Source forms around the helpers: text of a whole file -> text, unchanged where they do not apply.

def _args(text, i):
    """The end of the parenthesised list that starts at text[i] == '(' and its arguments."""
    depth, out, start = 0, [], i + 1
    for k in range(i, len(text)):
        c = text[k]
        if c in '({[':
            depth += 1
        elif c in ')}]':
            depth -= 1
            if depth == 0:
                out.append(text[start:k].strip())
                return k, out
        elif c == ',' and depth == 1:
            out.append(text[start:k].strip())
            start = k + 1
    return None, []


def in_place(text):
    """v = vec_add(v, x) as an operator += through a pointer (fn_0053cb00)."""
    out = []
    for line in text.split('\n'):
        m = re.match(r'( +)(\S.*?) = vec_(add|sub|madd)\(', line)
        if m and not re.fullmatch(r'v\d+', m.group(2)):
            end, args = _args(line, m.end() - 1)
            left = m.group(2)
            plain = lambda s: re.sub(r'\(\(vec\*\)\(&([\w>-]+)\)\)\[0\]', r'\1', s)
            if end is not None and line[end + 1:] == ';':
                swap = m.group(3) in ('add', 'madd') and plain(args[1]) == plain(left)
                if plain(args[0]) == plain(left) or swap:
                    x = args[0] if swap else args[1]
                    if m.group(3) == 'madd':
                        if args[2] == '(vector float){0, 0, 0, 0}':
                            line = f'{m.group(1)}vmul_to((vf4*)&{plain(left)}, {x});'
                    else:
                        line = f'{m.group(1)}v{m.group(3)}_to((vf4*)&{plain(left)}, {x});'
        out.append(line)
    return '\n'.join(out)


def elements(text):
    """A vector stored in a local and read as floats: hk_elem (fn_00da0504);
    a float stored in one, loaded as a vector and splatted: hk_splat (fn_00d8b168)."""
    m = re.search(r'^ +(?:unk_\w+_l l|char l\[\d+\] __attribute__\(\(aligned\(\d+\)\)\));\n', text, re.M)
    if not m:
        return text
    head, body = text[:m.start()], text[m.end():]
    plain = body
    # One spelling for the slots: @V48@ as a vector, @F48@ as a float.
    body = re.sub(r'\bFIELD\((vec|float), (?:\(&l\)|&l), (\d+)\)', lambda q: f'@{q.group(1)[0].upper()}{q.group(2)}@', body)
    body = re.sub(r'\bl\.f_([0-9a-f]+)\.v_(vec|float)\b', lambda q: f'@{q.group(2)[0].upper()}{int(q.group(1), 16)}@', body)
    types = {}
    for q in re.finditer(r'^    (vec|float) f_([0-9a-f]+);', text[text.find('_l {') if '_l {' in text else 0:].split('};')[0], re.M):
        types[q.group(2)] = q.group(1)
    body = re.sub(r'\bl\.f_([0-9a-f]+)\b(?!\.)', lambda q: f'@{types[q.group(1)][0].upper()}{int(q.group(1), 16)}@' if q.group(1) in types else q.group(0), body)
    changed = False
    for off in sorted({int(x) for x in re.findall(r'@V(\d+)@', body)}):
        sets = re.findall(rf'^( *)@V{off}@ = (.*);\n', body, re.M)
        lanes = [k for k in range(4) if f'@F{off + 4 * k}@' in body]
        fsets = re.findall(rf'^( *)@F{off}@ = (.*);\n', body, re.M)
        if len(sets) == 1 and body.count(f'@V{off}@') == 1 and lanes and not re.search('|'.join(rf'@F{off + 4 * k}@ = ' for k in lanes), body):
            reads = sum(body.count(f'@F{off + 4 * k}@') for k in lanes)
            line = f'{sets[0][0]}@V{off}@ = {sets[0][1]};\n'
            if reads == 1:
                body = body.replace(line, '')
                body = body.replace(f'@F{off + 4 * lanes[0]}@', f'hk_elem({sets[0][1]}, {lanes[0]})')
            elif lanes == [0]:                                  # read once into a float (fn_00fd9778)
                body = body.replace(line, f'{sets[0][0]}hf{off} = hk_elem({sets[0][1]}, 0);\n').replace(f'@F{off}@', f'hf{off}')
                head += f'    float hf{off};\n'
                if body.count(f'-hf{off}') == body.count(f'hf{off}') - 1:            # only its negative is used
                    body = body.replace(f'(-hf{off})', f'-hf{off}').replace(f'-hf{off}', f'hf{off}').replace(f'hf{off} = hk_elem', f'hf{off} = -hk_elem')
            else:
                body = body.replace(line, f'{sets[0][0]}hv{off} = {sets[0][1]};\n')
                for k in lanes:
                    body = body.replace(f'@F{off + 4 * k}@', f'hk_elem(hv{off}, {k})')
                head += f'    vector float hv{off};\n'
            changed = True
        elif not sets and len(fsets) >= 1 and lanes == [0] and body.count(f'@F{off}@') == len(fsets):
            # each store of the float with the load that follows it
            parts = re.split(rf'^ *@F{off}@ = (.*);\n', body, flags=re.M)
            new, good = parts[0], f'@V{off}@' not in parts[0]
            for value, after in zip(parts[1::2], parts[2::2]):
                q = re.search(rf'^ +(v\d+) = @V{off}@;\n', after, re.M)
                if f'vec_splat(@V{off}@, 0)' in after and after.count(f'@V{off}@') == 1:
                    after = after.replace(f'vec_splat(@V{off}@, 0)', f'hk_splat({value})')
                elif q and after.count(f'@V{off}@') == 1 and f'vec_splat({q.group(1)}, 0)' in after \
                        and len(re.findall(rf'(?<!vector float )\b{q.group(1)}\b', body)) == 2:
                    after = after.replace(q.group(0), '').replace(f'vec_splat({q.group(1)}, 0)', f'hk_splat({value})')
                else:
                    good = False
                new += after
            if good:
                body, changed = new, True
    if not changed:
        return text
    left = '@' in body or re.search(r'\bl\b', body)
    body = re.sub(r'@V(\d+)@', r'FIELD(vec, (&l), \1)', body)
    body = re.sub(r'@F(\d+)@', r'FIELD(float, &l, \1)', body)
    names = {q for q in re.findall(r'^ +vector float (v\d+);$', body, re.M) if len(re.findall(rf'\b{q}\b', body)) == 1}
    body = '\n'.join(x for x in body.split('\n') if x.strip()[13:-1] not in names or not x.strip().startswith('vector float '))
    return head + (m.group(0) if left else '') + body


def hk_bool(text):
    """An hkBool result: the lifted code writes it through a0 and returns a0."""
    m = re.search(r'^void\* (fn_\w+)\((\w+\*?) a0(?:, )?(.*)\) \{\n', text, re.M)
    if not m:
        return None
    q = re.search(r'( +)a0->f_0 = \(u8\)\((.*)\);\n +return \(void\*\)\(a0\);\n\}', text[m.end():])
    if not q or len(re.findall(r'\ba0\b', text[m.end():])) != 2:
        return None
    body = text[m.end():m.end() + q.start()]
    value = q.group(2)
    s = re.search(rf'^ +if \((.*)\) \{{\n +{value} = \(int\)\(([01])\);\n +\}} else \{{\n +{value} = \(int\)\(([01])\);\n +\}}\n$', body, re.M)
    if s and s.group(2) != s.group(3):
        body = body[:s.start()]
        body = re.sub(rf'^ +int {value};\n', '', body, flags=re.M)
        cond = s.group(1)
        if s.group(2) == '0':
            cond = cond[2:-1] if cond.startswith('!(') and cond.endswith(')') else f'!({cond})'
        value = cond
    params = re.sub(r'\ba(\d+)\b', lambda x: f'a{x.group(1)}', m.group(3))
    return text[:m.start()] + f'hkBool {m.group(1)}({params}) {{\n' + body + f'    return hkBool({value});\n}}' + text[m.end() + q.end():]


def no_result(text):
    """Without a result that is only an address left in r3."""
    if not re.search(r'^void\* fn_', text, re.M):
        return None
    if any(not re.fullmatch(r' +return \(void\*\)\(\(?&?a\d(?:->\w+)?\)?\);| +return \(void\*\)\(t\d+\);', x) for x in re.findall(r'^ +return\b.*$', text, re.M)):
        return None
    text = re.sub(r'^void\* (fn_\w+\([^\n]*\) \{)$', r'void \1', text, flags=re.M)
    text = re.sub(r'^    return \(void\*\)[^\n]*\n(?=\})', '', text, flags=re.M)
    return re.sub(r'^( +)return \(void\*\)[^\n]*$', r'\1return;', text, flags=re.M)


def reuse(text, any_operand=False):
    """A result put in the variable of an operand that is read there for the last
    time, as the operators that change a vector in place do (fn_00d8b168)."""
    lines = text.split('\n')
    token = re.compile(r'\bv\d+\b')
    decl = {m.group(1): k for k, x in enumerate(lines) if (m := re.match(r' +vector float (v\d+);$', x))}
    at, sets = defaultdict(set), defaultdict(set)
    for k, x in enumerate(lines):
        for n in token.findall(x):
            if decl.get(n) != k:
                at[n].add(k)
        m = VECTOR_SET.match(x)
        if m:
            sets[m.group(2)].add(k)
    breaks = [k for k, x in enumerate(lines) if x.strip().startswith('}') or re.match(r' *(?:for|while|do|goto|\w+:)\b', x)]
    fixed = set(re.findall(r'&(v\d+)\b', text))
    gone = set()
    for k in range(len(lines)):
        m = VECTOR_SET.match(lines[k])
        if not m or m.group(2) not in decl or k in gone:
            continue
        n = m.group(2)
        olds = [q for q in dict.fromkeys(token.findall(m.group(3))) if q in decl and q != n]
        for q in olds if any_operand else olds[:1]:
            if max(at[q]) != k or len(sets[n]) != 1 or n in fixed or q in fixed or any(min(at[q]) <= b <= k for b in breaks):
                continue
            for i in at[n]:
                lines[i] = re.sub(rf'\b{n}\b', q, lines[i])
            at[q] |= at.pop(n)
            sets[q] |= sets.pop(n)
            gone.add(decl.pop(n))
            break
    return '\n'.join(x for k, x in enumerate(lines) if k not in gone)


def same_variable(text):
    """A variable that is a copy of another on one path: that one, changed on
    the other path (fn_00512e68: a vector parameter)."""
    while True:
        lines = text.split('\n')
        names = _vectors(lines)
        for k, x in enumerate(lines):
            m = re.match(r' +(v\d+) = (q\d+|v\d+);$', x)
            if not m or m.group(1) not in names or m.group(1) == m.group(2) or not (m.group(2)[0] == 'q' or m.group(2) in names):
                continue
            n, q = m.groups()
            at = [i for i, y in enumerate(lines) if re.search(rf'\b{n}\b', y) and not re.match(rf' +vector float {n};$', y)]
            sets = [i for i in at if re.match(rf' +{n} = ', lines[i])]
            other = [i for i, y in enumerate(lines) if re.search(rf'\b{q}\b', y) and i > at[0] and i not in sets]
            if len(sets) < 2 or other or f'&{q}' in text or f'&{n}' in text or min(sets) != at[0]:
                continue
            new = [re.sub(rf'\b{n}\b', q, y) for y in lines if not re.match(rf' +vector float {n};$', y)]
            new = [y for y in new if y.strip() != f'{q} = {q};']
            text = '\n'.join(new)
            text = re.sub(r' else \{\n +\}(?=\n)', '', text)
            break
        else:
            return text


def in_memory(text):
    """A result built in its place, one operation at a time, as Havok's setAdd4
    and mul4 do: *o = vec_add(a, b); *o = vec_madd(*o, s, 0) (fn_00d8b168)."""
    lines = text.split('\n')
    out = []
    for x in lines:
        m = re.match(r'( +)(\S.*?) = (vec_\w+\(.*\));$', x)
        steps = []
        if m and not re.fullmatch(r'v\d+', m.group(2)) and '(' not in m.group(2).replace('((vec*)(&', '').replace('FIELD(', ''):
            pad, left, value = m.groups()
            while True:
                q = re.match(r'(vec_\w+)\(', value)
                if not q:
                    break
                end, args = _args(value, q.end() - 1)
                if end != len(value) - 1:
                    break
                inner = [i for i, a in enumerate(args) if re.match(r'vec_(?:add|sub|madd|nmsub|xor|max|min|sel)\(', a)]
                if len(inner) != 1:
                    break
                i = inner[0]
                rest = args[:i] + [left] + args[i + 1:]
                steps.append(f'{pad}{left} = {q.group(1)}({", ".join(rest)});')
                value = args[i]
            if steps:
                steps.append(f'{pad}{left} = {value};')
        out += steps[::-1] or [x]
    return '\n'.join(out)


def tidy_vectors(code, join):
    """Vector variables never read dropped; with join, one set and read once,
    with only vector assignments between, becomes part of its reader."""
    lines = code.split('\n')
    decl, uses, sets = {}, defaultdict(set), defaultdict(set)      # line of the declaration; lines naming it; lines setting it
    count = defaultdict(int)
    for k, x in enumerate(lines):
        m = re.match(r' +vector float (v\d+);$', x)
        if m:
            decl[m.group(1)] = k
    token = re.compile(r'\bv\d+\b')
    assign = re.compile(r' +(v\d+) = (.*);$')

    def enter(k):
        for n in token.findall(lines[k]):
            uses[n].add(k)
            count[n] += 1
        m = assign.match(lines[k])
        if m:
            sets[m.group(1)].add(k)

    def leave(k):
        for n in token.findall(lines[k]):
            uses[n].discard(k)
            count[n] -= 1
        m = assign.match(lines[k])
        if m:
            sets[m.group(1)].discard(k)
        return token.findall(lines[k])

    for k in range(len(lines)):
        enter(k)
    gone = set()
    todo = list(decl)
    while todo:
        n = todo.pop()
        if n not in decl or count[n] > 1 + len(sets[n]):
            continue
        for k in [*sets[n], decl.pop(n)]:
            todo += leave(k)
            gone.add(k)
    for n in sorted(decl, key=lambda q: int(q[1:])) if join else ():
        if len(sets[n]) != 1 or count[n] != 3:
            continue
        k, = sets[n]
        value = assign.match(lines[k]).group(2)
        pad = re.match(r' *', lines[k]).group()
        # a loop's update, v3 = v5 at its end: v3 is set where v5 was
        r = max(uses[n] - {k, decl[n]})
        m = re.fullmatch(rf'{pad}(v\d+) = {n};', lines[r])
        if m and m.group(1) in decl and r > k and not any(k < i < r for i in uses[m.group(1)]) \
                and all(i in gone or lines[i].startswith(pad) and lines[i][len(pad)] not in '}' for i in range(k, r)):
            for q in (k, r, decl[n]):
                leave(q)
            gone |= {r, decl[n]}
            lines[k] = f'{pad}{m.group(1)} = {value};'
            enter(k)
            continue
        j = k + 1
        reads = set(re.findall(r'\b(?:v|hf|hv|q)\d+\b', value))
        while j < len(lines) and (j in gone or j not in uses[n] and (m := re.match(rf'{pad}((?:v|hf|hv)\d+) = .*;$', lines[j]))
                                  and m.group(1) not in reads):
            j += 1
        if j >= len(lines) or j not in uses[n] or not lines[j].startswith(pad) or lines[j][len(pad)] in ' }':
            continue
        if f'&{n}' in lines[j] or len(value) + len(lines[j]) > 3000:
            continue
        for q in (k, j, decl[n]):
            leave(q)
        gone |= {k, decl[n]}
        lines[j] = re.sub(rf'\b{n}\b', lambda m: value, lines[j], count=1)
        enter(j)
    for k, x in enumerate(lines):                    # a helper with several results, none of them read
        m = re.match(r' +\w+\(.*?((?:, &v\d+)+)\);$', x) if k not in gone else None
        if m and all(n in decl and count[n] == 2 for n in re.findall(r'v\d+', m.group(1))):
            gone.add(k)
            gone |= {decl[n] for n in re.findall(r'v\d+', m.group(1))}
    return '\n'.join(x for k, x in enumerate(lines) if k not in gone)


VECTOR_SET = re.compile(r'( +)((?:v|hf|hv)\d+) = (.*);$')


def _vectors(lines):
    return {m.group(1) for x in lines if (m := re.match(r' +vector float (v\d+);$', x))}


def direct_loads(text):
    """Vectors read where they are used, each time, as from a const reference
    (fn_00da0858), not loaded into a variable first; then single uses joined."""
    lines = text.split('\n')
    names = _vectors(lines)
    k = 0
    while k < len(lines):
        m = VECTOR_SET.match(lines[k])
        if m and m.group(2) in names and 'vec_' not in m.group(3) and re.search(r'->|FIELD\(|\[|\bl\.', m.group(3)) and '){' not in m.group(3):
            n, value, pad = m.group(2), m.group(3), m.group(1)
            at = [i for i, x in enumerate(lines) if re.search(rf'\b{n}\b', x) and not re.match(rf' +vector float {n};$', x)]
            if at and at[0] == k and len(at) > 1 and not any(re.match(rf' +{n} = ', lines[i]) for i in at[1:]) \
                    and all((q := VECTOR_SET.match(lines[i])) and (q.group(2) in names or q.group(2)[0] == 'h') and q.group(1) == pad for i in range(k + 1, at[-1])) \
                    and lines[at[-1]].startswith(pad) and lines[at[-1]][len(pad)] != ' ' and f'&{n}' not in text:
                for i in at[1:]:
                    lines[i] = re.sub(rf'\b{n}\b', lambda _: value, lines[i])
                del lines[k]
                lines[next(i for i, x in enumerate(lines) if re.match(rf' +vector float {n};$', x))] = '    '
                continue
        k += 1
    return tidy_vectors('\n'.join(x for x in lines if x != '    '), True)


def in_target(text):
    """The variable a stored result is computed from, for the last time, is the
    target itself: out.setCross(u, v); out.normalize3() (fn_00da0858)."""
    lines = text.split('\n')
    names = _vectors(lines)
    k = 0
    while k < len(lines):
        m = re.match(r'( +)(\S.*?) = (.*);$', lines[k])
        if m and m.group(2) not in names and not re.match(r'\(?(?:hk_elem|vec_extract)', m.group(3)) and re.search(r'->|FIELD\(|\[|\bl\.', m.group(2)) and re.search(r'\bv\d+\b|vec_|\bdot|cross', m.group(3)):
            pad, left, value = m.groups()
            for n in dict.fromkeys(re.findall(r'\bv\d+\b', value)):
                if n not in names or re.search(rf'\b{n}\b', left):
                    continue
                at = [i for i, x in enumerate(lines) if re.search(rf'\b{n}\b', x) and not re.match(rf' +vector float {n};$', x)]
                if at[-1] != k or f'&{n}' in text or not all((q := VECTOR_SET.match(lines[i])) and q.group(2) in names and q.group(1) == pad and left not in lines[i] for i in range(at[0], k)):
                    continue
                for i in at:
                    lines[i] = re.sub(rf'\b{n}\b', lambda _: left, lines[i])
                if lines[k] == f'{pad}{left} = {left};':
                    del lines[k]
                    k -= 1
                lines = [x for x in lines if not re.match(rf' +vector float {n};$', x)]
                k -= 1
                break
        k += 1
    return '\n'.join(lines)


CALL = re.compile(r'\b(?:' + '|'.join(HELPERS) + r')\b')


def _member(x):
    """(object, byte offset) of a vector member, or None."""
    m = re.fullmatch(r'(\w+(?:->\w+)*(?:->|\.))f_([0-9a-f]+)', x)
    if m:
        return m.group(1), int(m.group(2), 16)
    m = re.fullmatch(r'FIELD\(vec, \(&(\w+->)f_([0-9a-f]+)\), (\d+)\)', x)
    if m:
        return m.group(1), int(m.group(2), 16) + int(m.group(3))
    m = re.fullmatch(r'\(\(vec\*\)\(&(\w+->)f_([0-9a-f]+)\)\)\[(\d+)\]', x)
    if m:
        return m.group(1), int(m.group(2), 16) + 16 * int(m.group(3))
    m = re.fullmatch(r'FIELD\(vec, (.*), (\d+)\)', x)
    if m:
        return m.group(1), int(m.group(2))


def columns(text):
    """A rotation or transform whose columns lie one after another, as one
    object read through its col(i) (fn_00c8e19c)."""
    out, i = [], 0
    for m in re.finditer(r'\bhk_(?:rot|rot_inv|transform|quat_rot)\(', text):
        if m.start() < i:
            continue
        end, args = _args(text, m.end() - 1)
        if end is None:
            continue
        n = 4 if 'transform' in m.group() else 1 if 'quat' in m.group() else 3
        at = [_member(a.strip()) for a in args[:n]]
        if None in at or any(a[0] != at[0][0] or a[1] != at[0][1] + 16 * k for k, a in enumerate(at)):
            continue
        out.append(text[i:m.end()] + f'*(const hk_{f"mat{n}" if n > 1 else "col"}*)&{args[0].strip()}, {columns(args[n])})')
        i = end + 1
    return ''.join(out) + text[i:]


PRODUCT = re.compile(r'( +)(.*?) = mat4_vec\(')


def products(text):
    """Four mat4_vec with the same matrix, of the four columns of another:
    vectormath's Matrix4 * Matrix4 (fn_00be97a0)."""
    count = 0
    while True:
        lines = text.split('\n')
        value, sets, calls = {}, defaultdict(int), []
        for k, x in enumerate(lines):
            m = VECTOR_SET.match(x)
            if m:
                sets[m.group(2)] += 1
                value[m.group(2)] = m.group(3)
            m = PRODUCT.match(x)
            if m:
                end, args = _args(x, m.end() - 1)
                if end is not None and x[end + 1:] == ';' and len(args) == 5:
                    calls.append((k, m.group(1), m.group(2), args))

        def member(x):
            at = _member(value[x] if x in value and sets[x] == 1 else x)
            m = re.fullmatch(r'(m\d+_\.)c(\d)\.m', x)
            return (m.group(1), 16 * int(m.group(2))) if m else at

        def matrix(cols):
            at = [member(c) for c in cols]
            return at if None not in at and all(a == (at[0][0], at[0][1] + 16 * i) for i, a in enumerate(at)) else None

        def whole(x):
            x = value[x] if x in value and not x.startswith('m') else x
            m = re.fullmatch(r'(m\d+_)\.c0\.m', x)
            return m.group(1) if m else f'*(vm_mat4*)&{x}'

        hit = None
        for k, pad, left, args in calls:
            a = matrix(args[:4])
            if a is None:
                continue
            group = [c for c in calls if c[1] == pad and matrix(c[3][:4]) == a and k <= c[0] < k + 30]
            at = [(member(c[3][4]), c) for c in group]
            at = sorted(((b, c) for b, c in at if b is not None), key=lambda z: z[0])
            for i in range(len(at) - 3):
                b0 = at[i][0]
                four = [c for b, c in at if b[0] == b0[0] and b[1] - b0[1] in (0, 16, 32, 48)]
                if len(four) == 4 and len({c[3][4] for c in four}) == 4 and all(lines[j].startswith(pad) for j in range(min(c[0] for c in four), max(c[0] for c in four))):
                    hit = four
                    break
            if hit:
                break
        if not hit:
            return tidy_vectors(text, True) if count else text
        first, last = min(c[0] for c in hit), max(c[0] for c in hit)
        pad = hit[0][1]
        product = f'{whole(hit[0][3][0])} * {whole(hit[0][3][4])}'
        drop, target, lefts = {c[0] for c in hit}, [], [c[2] for c in hit]
        for left in lefts:                                     # where the columns end up
            if left in value:
                use = [k for k, x in enumerate(lines) if re.search(rf'\b{left}\b', x) and k not in drop and not re.match(rf' +vector float {left};$', x)]
                m = re.fullmatch(rf'{pad}(\S.*?) = {left};', lines[use[0]]) if len(use) == 1 else None
                target.append((_member(m.group(1)), m.group(1), use[0]) if m else (None, None, None))
            else:
                target.append((_member(left), left, None))
        t0 = target[0][0]
        if t0 is not None and all(t[0] == (t0[0], t0[1] + 16 * i) for i, t in enumerate(target)):
            drop |= {t[2] for t in target if t[2] is not None}
            lines[last] = f'{pad}*(vm_mat4*)&{target[0][1]} = {product};'
            drop.discard(last)
            text = '\n'.join(x for k, x in enumerate(lines) if k not in drop)
        else:
            if any(left not in value for left in lefts):
                return tidy_vectors(text, True) if count else text
            name = f'm{count}_'
            lines[last] = f'{pad}vm_mat4 {name}({product});' if False else f'{pad}{name} = {product};'
            drop.discard(last)
            lines = [x for k, x in enumerate(lines) if k not in drop]
            lines = [re.sub(r'\bv\d+\b', lambda m: f'{name}.c{lefts.index(m.group())}.m' if m.group() in lefts else m.group(), x)
                     if not re.match(r' +vector float v\d+;$', x) else x for x in lines]
            d = next(k for k, x in enumerate(lines) if re.match(r' +vector float v\d+;$', x))
            lines.insert(d, f'    vm_mat4 {name};')
            text = '\n'.join(lines)
        count += 1


def vector_members(text):
    """Vectors read through the address of a member the record has as one
    byte and padding, ((vec*)(&a1->f_10))[0]: members of type vec
    (fn_00c8e110: the address became a register of its own)."""
    use = re.compile(r'\(\(vec\*\)\(&(\w+)->f_([0-9a-f]+)\)\)\[(\d+)\]|FIELD\(vec, \(&(\w+)->f_([0-9a-f]+)\), (\d+)\)')
    kinds = dict((n, t) for t, n in re.findall(r'\b(unk_\w+)\* (\w+)(?=[,);]| =)', text))
    wanted = defaultdict(set)
    for m in use.finditer(text):
        n, f, k = (m.group(1), m.group(2), 16 * int(m.group(3))) if m.group(1) else (m.group(4), m.group(5), int(m.group(6)))
        if n in kinds and k % 16 == 0 and int(f, 16) % 16 == 0:
            wanted[kinds[n], int(f, 16)].add(k)
    done = {}
    for (tag, low), ks in wanted.items():
        m = re.search(rf'(?m)^struct {tag} \{{\n(?:    .*\n)*?    u8 f_{low:x};\n(?:    char pad_{low + 1:x}\[(\d+)\];\n)?', text)
        if not m:
            continue
        room = 1 + int(m.group(1) or 0)
        last = text[m.end()] == '}'                          # the record may go on
        count = max(ks) // 16 + 1
        if room < 16 * count and not last or room > 1 and room < 15:
            continue
        i = text.index(f'    u8 f_{low:x};\n', m.start())
        new = ''.join(f'    vec f_{low + 16 * k:x};\n' for k in range(count))
        if room > 16 * count:
            new += f'    char pad_{low + 16 * count:x}[{room - 16 * count}];\n'
        text = text[:i] + new + text[m.end():]
        done[tag, low] = True

    def sub(m):
        n, f, k = (m.group(1), m.group(2), 16 * int(m.group(3))) if m.group(1) else (m.group(4), m.group(5), int(m.group(6)))
        return f'{n}->f_{int(f, 16) + k:x}' if (kinds.get(n), int(f, 16)) in done and k % 16 == 0 else m.group()
    return use.sub(sub, text)


def _place(x):
    """(object, byte offset) like _member, for members of the frame record l too."""
    m = re.fullmatch(r'\(&l\)->f_([0-9a-f]+)', x)
    if m:
        return 'l.', int(m.group(1), 16)
    m = re.fullmatch(r'FIELD\(vec, \(char\*\)\(&l\.f_([0-9a-f]+)\)(?: \+ (\d+))?, (\d+)\)', x)
    if m:
        return 'l.', int(m.group(1), 16) + int(m.group(2) or 0) + int(m.group(3))
    m = re.fullmatch(r'(r\d+_)\.(?:r\.)?(?:c(\d)|t)\.v', x)
    if m:
        return m.group(1), 16 * int(m.group(2) or 3)
    at = _member(x)
    if at:
        b = re.fullmatch(r'(.*) \+ (\d+)', at[0])
        if b and b.group(1).count('(') == b.group(1).count(')'):
            return b.group(1), at[1] + int(b.group(2))
    return at


ROTATE = re.compile(r'( +)(.*?) = (hk_rot|hk_rot_inv)\(')


def _matrix(place, kind):
    """The lvalue for a matrix of that kind at a place."""
    if place[1] == 0 and re.fullmatch(r'r\d+_', place[0]):
        return place[0]
    if place[0] == 'l.':
        return f'*({kind}*)&(&l)->f_{place[1]:x}'
    if place[0].endswith(('->', '.')):
        return f'*({kind}*)&{place[0]}f_{place[1]:x}'
    return f'*({kind}*)&FIELD(vec, {place[0]}, {place[1]})'


def rotation_products(text):
    """Havok's matrix and transform products: the left side copied to a
    local, then each column rotated by it, the last column first
    (fn_00cc0594, fn_00cc0464, fn_00c89860)."""
    while True:
        lines = text.split('\n')
        value, sets, rots, stores = {}, defaultdict(int), [], []
        for k, x in enumerate(lines):
            m = re.fullmatch(r'( +)(\S.*?) = (.*);', x)
            if not m or re.match(r' +vector float ', x):
                continue
            left, right = m.group(2), m.group(3)
            if re.fullmatch(r'v\d+', left):
                sets[left] += 1
                value[left] = (k, right)
            r = ROTATE.match(x)
            if r:
                end, args = _args(x, r.end() - 1)
                if end is not None and x[end + 1:] == ';' and len(args) == 4:
                    rots.append((k, r.group(1), left, r.group(3), args))
                    continue
            if _place(left):
                stores.append((k, _place(left), right))

        def at(x):
            if x in value and sets[x] == 1:
                return _place(value[x][1])
            return _place(x)

        def source(place, before):
            """Where a frame vector was copied from."""
            hits = [(k, r) for k, p, r in stores if p == place and k < before]
            return (hits[-1][0], at(hits[-1][1])) if hits else (None, None)

        def product(group):
            """(left, right, target, lines of the copies) if the rotations are one product."""
            n = len(group)
            if len({r[3] for r in group}) != 1 or len({r[1] for r in group}) != 1:
                return None
            b = [at(r[4][3]) or next((q for k, q, w in stores if w == r[4][3] and k < r[0]), None) for r in group]
            if None in b or any(x != (b[-1][0], b[-1][1] + 16 * (n - 1 - k)) for k, x in enumerate(b)):
                return None
            c1, c2 = {at(r[4][1]) for r in group}, {at(r[4][2]) for r in group}
            if len(c1) != 1 or len(c2) != 1 or None in c1 | c2:
                return None
            c1, c2 = c1.pop(), c2.pop()
            if c1[0] != 'l.' or c2 != ('l.', c1[1] + 16):
                return None
            local = c1[1] - 16
            copied_ = [source(('l.', local + 16 * k), group[0][0]) for k in range(3)]
            if any(c[1] is None for c in copied_):
                return None
            a = copied_[0][1]
            if any(c[1] != (a[0], a[1] + 16 * k) for k, c in enumerate(copied_)) or not {at(r[4][0]) for r in group} <= {a, ('l.', local)}:
                return None
            to = []
            for r in reversed(group):
                p = _place(r[2])
                if p is None and re.fullmatch(r'v\d+', r[2]):
                    s = [q for k, q, w in stores if w == r[2]]
                    p = next((q for q in s if q[0] == 'l.'), s[0] if s else None)
                to.append(p)
            if None in to or any(q != (to[0][0], to[0][1] + 16 * k) for k, q in enumerate(to)):
                return None
            return a, b[-1], to[0], {c[0] for c in copied_}

        found = None
        for n in (4, 3):
            for i in range(len(rots) - n + 1):
                group = rots[i:i + n]
                hit = product(group)
                if hit and n == 4:                      # and the translation added
                    add = None
                    a, b, to, gone = hit
                    for k in range(group[0][0] + 1, min(group[-1][0] + 6, len(lines))):
                        m = re.fullmatch(r' +(\S.*?) = vec_add\((.*)\);| +vadd_to\(\(vf4\*\)&(.*)\);', lines[k])
                        if not m:
                            continue
                        args = _args('(' + (m.group(2) or m.group(3)) + ')', 0)[1]
                        left = m.group(1) or args[0]
                        if len(args) == 2 and _place(left) == (to[0], to[1] + 48) and at(args[0]) in ((to[0], to[1] + 48), None) and at(args[1]) == (a[0], a[1] + 48):
                            add = k
                    if add is None or group[0][3] != 'hk_rot':
                        hit = None
                    else:
                        gone.add(add)
                if hit:
                    found = group, hit
                    break
            if found:
                break
        if not found:
            break
        group, (a, b, to, drop) = found
        last, pad, inverse = max([group[-1][0]] + list(drop)), group[0][1], group[0][3] == 'hk_rot_inv'
        kind = 'hk_mat4' if len(group) == 4 else 'hk_mat3'
        call = {(4, False): 'hk_xform_mul', (3, False): 'hk_mat_mul', (3, True): 'hk_mat_inv_mul'}[len(group), inverse]
        drop = drop | {r[0] for r in group}
        values = {r[2] for r in group if re.fullmatch(r'v\d+', r[2])}
        for k, x in enumerate(lines):                  # a column set through a variable
            m = re.fullmatch(r'( +)(\S.*?) = (v\d+);', x)
            if m and m.group(3) in values and _place(m.group(2)) and _place(m.group(2))[0] == to[0]:
                drop.add(k)
        const = '' if inverse else 'const '
        lines[last] = f'{pad}{call}(&{_matrix(to, kind)}, {_matrix(a, const + kind)}, {_matrix(b, "const " + kind)});'
        drop.discard(last)
        columns_ = {r[2]: (to[0], to[1] + 16 * (len(group) - 1 - k)) for k, r in enumerate(group) if r[2] in values}
        for k, x in enumerate(lines):
            if k not in drop and k != last and not re.match(r' +vector float ', x):
                lines[k] = re.sub(r'\bv\d+\b', lambda m: _vector(columns_[m.group()]) if m.group() in columns_ else m.group(), x)
        text = '\n'.join(x for k, x in enumerate(lines) if k not in drop)
    if 'hk_mat_' in text or 'hk_xform_' in text:
        text = inverse_transforms(text)
        text = frame_matrices(tidy_vectors(text, True))
        if len(re.findall(r'\bl\b', text)) == 1:
            text = re.sub(r'^ +unk_\w+_l l;\n', '', text, flags=re.M)
    return text


def unused(text):
    """Without the variables that are set and never read."""
    while True:
        count = Counter(re.findall(r'\bv\d+\b', re.sub(r'(?m)^ +vector float v\d+;\n', '', text)))
        gone = [n for n in re.findall(r'(?m)^ +(v\d+) = [^;]*;$', text) if count[n] == 1]
        if not gone:
            return re.sub(r'(?m)^ +vector float (v\d+);\n', lambda m: m.group() if count[m.group(1)] else '', text)
        text = re.sub(r'(?m)^ +(?:%s) = [^;]*;\n' % '|'.join(gone), '', text)


def quaternion_matrices(text):
    """hk_quat_cols and the stores of the three columns as hk_quat_mat, which
    writes the matrix itself (fn_00c8945c, fn_00c8963c)."""
    lines, k = text.split('\n'), 0
    while k < len(lines):
        m = re.match(r'( +)hk_quat_cols\(', lines[k])
        end, args = _args(lines[k], m.end() - 1) if m else (None, ())
        k += 1
        if end is None or len(args) != 6:
            continue
        cols = [a.lstrip('&') for a in args[3:]]
        names = {c: i for i, c in enumerate(cols)}             # and the variables they are copied to
        for x in lines[k:]:
            c = re.fullmatch(r' +(v\d+) = (v\d+);', x)
            if c and c.group(2) in cols:
                names[c.group(1)] = cols.index(c.group(2))
        to, drop = {}, set()
        for j in range(k, len(lines)):
            s = re.fullmatch(r' +(\S.*?) = (v\d+);', lines[j])
            if s and s.group(2) in names:
                if re.fullmatch(r'v\d+', s.group(1)):
                    drop.add(j)
                elif _place(s.group(1)) and names[s.group(2)] not in to:
                    to[names[s.group(2)]] = _place(s.group(1))
                    drop.add(j)
                    last = j
        if len(to) != 3 or any(to[i] != (to[0][0], to[0][1] + 16 * i) for i in range(3)):
            continue
        q, value = args[0], None
        for x in lines[:k]:
            s = re.fullmatch(r' +(v\d+) = (.*);', x)
            if s and s.group(1) == q and _place(s.group(2)):
                value = s.group(2)
        q = f'*(const hk_col*)&{value or q}' if value or re.fullmatch(r'v\d+', q) or _place(q) else None
        if q is None:
            continue
        lines[last] = f'{m.group(1)}hk_quat_mat(&{_matrix(to[0], "hk_mat3")}, {q}, {args[1]}, {args[2]});'
        for j, x in enumerate(lines):                          # the third step of each column, computed before the helper was found
            s = re.match(r' +(v\d+) = vec_sel\(', x)
            if s and s.group(1) in names:
                drop.add(j)
        new = [x for j, x in enumerate(lines) if j not in drop - {last} and j != k - 1]
        at = {n: _vector((to[0][0], to[0][1] + 16 * i)) for n, i in names.items()}
        lines = [x if re.match(r' +vector float ', x) else re.sub(r'\bv\d+\b', lambda v: at.get(v.group(), v.group()), x) for x in new]
        k = 0
    r = '\n'.join(lines)
    return unused(r) if r != text else r


def frame_vectors(text, backwards=False):
    """The vectors of the frame record l as locals of their own
    (fn_00c8963c, fn_00c89710)."""
    m = re.search(r'^struct (unk_\w+_l) \{\n((?:    .*;\n)+)\};\n', text, re.M)
    d = re.search(r'^    unk_\w+_l l;\n', text, re.M)
    if not m or not d:
        return text
    fields = [f for f in m.group(2).split('\n') if f and ' pad_' not in f]
    names = [f.split()[1][:-1] for f in fields if re.fullmatch(r'    vec f_[0-9a-f]+;', f)]
    if len(names) != len(fields):
        return text
    head, body = text[:d.start()], text[d.end():]
    body = body.replace('(&l)->', 'l.').replace('((&l))', f'(&l.{names[0]})').replace('(char*)(&l)', f'(char*)(&l.{names[0]})')
    if f'l.{names[0]}' in body and names[0] != 'f_0' and '(&l)' in d.string[d.end():]:
        return text
    used = [n for n in names if re.search(rf'\bl\.{n}\b', body)]
    body = re.sub(r'&l\.(f_[0-9a-f]+)\b', r'&\1_', body)
    body = re.sub(r'\*\((?:const )?hk_col\*\)&(f_[0-9a-f]+_)\b', r'\1', body)
    body = re.sub(r'\bl\.(f_[0-9a-f]+)\b', r'\1_.v', body)
    if re.search(r'\bl\b', body) or not used:
        return text
    order = used[::-1] if backwards else used
    return head.replace(m.group(), '').replace(f'struct {m.group(1)};\n', '') + ''.join(f'    hk_col {n}_;\n' for n in order) + body


def _vector(place):
    """The vector member at a place."""
    if place[0] == 'l.':
        return f'(&l)->f_{place[1]:x}'
    if re.fullmatch(r'r\d+_', place[0]):
        return f'{place[0]}.c{place[1] // 16}.v'
    return f'{place[0]}f_{place[1]:x}' if place[0].endswith(('->', '.')) else f'FIELD(vec, {place[0]}, {place[1]})'


def inverse_transforms(text):
    """hk_mat_inv_mul and the translation after it: one product (fn_00c89c3c)."""
    lines = text.split('\n')
    for k, x in enumerate(lines[:-1]):
        m = re.match(r'( +)hk_mat_inv_mul\(', x)
        n = re.match(r'( +)(.*?) = hk_rot_inv\(', lines[k + 1])
        if not m or not n:
            continue
        places = [_place(re.sub(r'^&?\*\((?:const )?hk_mat3\*\)&', '', a)) for a in _args(x, m.end() - 1)[1]]
        args = _args(lines[k + 1], n.end() - 1)[1]
        if None in places or len(args) != 4 or not args[3].startswith('vec_sub('):
            continue
        to, a, b = places
        s = _args(args[3], 7)[1]
        if _place(n.group(2)) == (to[0], to[1] + 48) and [_place(c) for c in args[:3]] == [(a[0], a[1] + 16 * i) for i in range(3)] \
                and [_place(c) for c in s] == [(b[0], b[1] + 48), (a[0], a[1] + 48)]:
            lines[k] = f'{m.group(1)}hk_xform_inv_mul(&{_matrix(to, "hk_mat4")}, {_matrix(a, "hk_mat4")}, {_matrix(b, "const hk_mat4")});'
            lines[k + 1] = None
            return inverse_transforms('\n'.join(x for x in lines if x is not None))
    return text


FRAME = re.compile(r'\(&l\)->f_[0-9a-f]+\b|FIELD\(vec, \(char\*\)\(&l\.f_[0-9a-f]+\)(?: \+ \d+)?, \d+\)')


def frame_matrices(text):
    """Matrices in the frame record l as locals of their own, and the
    copies of whole matrices to and from them as assignments."""
    size = {}
    for kind, at in re.findall(r'\*\((?:const )?(hk_mat[34])\*\)&\(&l\)->f_([0-9a-f]+)', text):
        size[int(at, 16)] = max(size.get(int(at, 16), 3), int(kind[-1]))
    if not size:
        return text
    names = {}
    for low in sorted(size):
        if not any(o < low < o + 16 * size[o] for o in names):
            names[low] = f'r{len(names)}_'

    def column(m):
        p = _place(m.group())
        for low, n in names.items():
            if p and low <= p[1] < low + 16 * size[low]:
                c = (p[1] - low) // 16
                return n + ('.t.v' if c == 3 else f'.r.c{c}.v' if size[low] == 4 else f'.c{c}.v')
        return m.group()

    def whole(m):
        low = int(m.group(2), 16)
        return names[low] + ('.r' if m.group(1) == 'hk_mat3' and size[low] == 4 else '') if low in names else m.group()
    text = re.sub(r'\*\((?:const )?(hk_mat[34])\*\)&\(&l\)->f_([0-9a-f]+)\b', whole, text)
    text = FRAME.sub(column, text)
    d = re.search(r'^ +(?:unk_\w+_l l|vector float v\d+);$', text, re.M)
    if not d:
        return text
    text = text[:d.start()] + ''.join(f'    hk_mat{size[o]} {n};\n' for o, n in names.items()) + text[d.start():]
    for o, n in names.items():
        text = _frame_copies(text, n, size[o])
    return tidy_vectors(text, True)


def _frame_copies(text, name, size):
    cols = [f'{name}.r.c{k}.v' for k in range(3)] + [f'{name}.t.v'] if size == 4 else [f'{name}.c{k}.v' for k in range(3)]
    lines = text.split('\n')
    value = {m.group(2): (k, m.group(3)) for k, x in enumerate(lines) if (m := VECTOR_SET.match(x))}
    sets = [(k, m.group(1), m.group(2)) for k, x in enumerate(lines) if (m := re.fullmatch(r' +(\S.*?) = (.*);', x)) and not re.match(r' +vector float ', x)]
    kind = f'hk_mat{size}'
    into, out_of = {}, defaultdict(dict)
    for k, left, right in sets:
        where = value.get(right)
        if left in cols:
            into.setdefault(cols.index(left), (k, where[0] if where else k, _place(where[1] if where else right)))
        elif (where[1] if where else right) in cols and _place(left):
            c = cols.index(where[1] if where else right)
            p = _place(left)
            out_of[p[0], p[1] - 16 * c][c] = (k, where[0] if where else k)
    drop = set()
    if len(into) == size and all(v[2] and v[2] == (into[0][2][0], into[0][2][1] + 16 * c) for c, v in into.items()):
        last = max(v[0] for v in into.values())
        source = _matrix(into[0][2], 'const ' + kind)
        pad = re.match(' +', lines[last]).group()
        lines[last] = f'{pad}{name} = {source};' if size == 4 else f'{pad}hk_mat_set(&{name}, {source});'
        drop |= {v[0] for v in into.values()} - {last}
    for (o, low), cs in out_of.items():
        if len(cs) == size:
            last = max(v[0] for v in cs.values())
            pad = re.match(' +', lines[last]).group()
            goal = _matrix((o, low), kind)
            lines[last] = f'{pad}{goal} = {name};' if size == 4 else f'{pad}hk_mat_set(&{goal}, {name});'
            drop |= {v[0] for v in cs.values()} - {last}
    return '\n'.join(x for k, x in enumerate(lines) if k not in drop)


UNITS = []


def copies(text):
    """Four vectors moved from one place to another, each through a variable
    or straight: a matrix assigned (fn_00b69b78's second branch)."""
    global UNITS
    UNITS = UNITS or [re.sub(r'\s+', ' ', literal(('M', '00000000' * k + '3f800000' + '00000000' * (3 - k)))) for k in range(4)]
    member = lambda x: ('identity', 16 * UNITS.index(x)) if x in UNITS else _member(x)
    lines = text.split('\n')
    count = defaultdict(int)
    for w in re.findall(r'\bv\d+\b', text):
        count[w] += 1
    loads, moves = {}, []                 # variable -> (line, place); (first line, last line, source, target, target text)
    for k, x in enumerate(lines):
        m = re.fullmatch(r'( +)(\S.*?) = (.*);', x)
        if not m or re.match(r' +vector float ', x):
            if re.search(r'\{$|^ *\}', x):
                loads = {}
            continue
        left, right = m.group(2), m.group(3)
        if re.fullmatch(r'v\d+', left):
            if member(right):
                loads[left] = (k, member(right), right)
            continue
        to = _member(left)
        if to is None:
            continue
        if right in loads and count[right] == 3:
            moves.append((loads[right][0], k, loads[right][1], to, left, loads[right][2], m.group(1)))
        elif member(right):
            moves.append((k, k, member(right), to, left, right, m.group(1)))
    drop, put, used = set(), {}, set()
    for i, a in enumerate(moves):
        group = [m for m in moves if m[3][0] == a[3][0] and m[2][0] == a[2][0] and 0 <= m[3][1] - a[3][1] < 64
                 and m[3][1] - a[3][1] == m[2][1] - a[2][1] and m[6] == a[6] and (m[3][1] - a[3][1]) % 16 == 0]
        if len(group) != 4 or len({m[3][1] for m in group}) != 4 or any(id(m) in used for m in group):
            continue
        first, last = min(m[0] for m in group), max(m[1] for m in group)
        if last - first > 12 or any(re.search(r'[{}]$', lines[j]) for j in range(first, last)):
            continue
        source = 'vm_identity()' if a[2][0] == 'identity' else f'*(vm_mat4*)&{a[5]}'
        if source == 'vm_identity()' and a[2][1]:
            continue
        put[last] = f'{a[6]}*(vm_mat4*)&{a[4]} = {source};'
        used |= {id(m) for m in group}
        drop |= {m[0] for m in group} | {m[1] for m in group}
    if not put:
        return text
    return tidy_vectors('\n'.join(put.get(k, x) for k, x in enumerate(lines) if k not in drop or k in put), True)


def copied(text):
    """A matrix copied as the result of a getter that returns a local copy
    (fn_0009c870): the loads are in another order."""
    lines = text.split('\n')
    whole = re.compile(r'\(?\*\(vm_mat4\*\)&?.*|\(\(rec_vm_mat4_\d+\*\)\(.*\)\)->m\[[^\]]*\]|a\d+->m\[[^\]]*\]|a\d+')
    refs = set(re.findall(r'\bvm_mat4& (a\d+)', text))
    for k, x in enumerate(lines):
        m = re.fullmatch(r'( +(?:return|(\S.*?) =) )(\S.*);', x)
        if not m or ' * ' in m.group(3) or not whole.fullmatch(m.group(3)) or re.match(r' +vector', x):
            continue
        if re.fullmatch(r'a\d+', m.group(3)) and m.group(3) not in refs:
            continue
        if m.group(2) is None and not re.search(r'^vm_mat4 fn_', text, re.M):
            continue
        lines[k] = f'{m.group(1)}vm_copy({m.group(3)});'
    return '\n'.join(lines)


COLUMNS = {'hk_col': ['.v'], 'hk_mat3': [f'.c{k}.v' for k in range(3)], 'hk_mat4': [f'.r.c{k}.v' for k in range(3)] + ['.t.v'],
           'vm_mat4': [f'.c{k}.m' for k in range(4)]}
PATH = r'\w+(?:->f_[0-9a-f]+)*->f_[0-9a-f]+'


def typed_members(text):
    """*(const hk_col*)&a1->f_10 as a member that has that type: GCC gives
    the address of a cast member a register (fn_00c8e110). text: the
    declarations and the code."""
    body = re.sub(r'(?m)^struct (\w+) \{\n(?:    .*\n)*?\};\n', '', text)
    records = {m.group(1): dict((f, t) for t, f in re.findall(r'    (.*?) ?\bf_([0-9a-f]+);', m.group(2)))
               for m in re.finditer(r'(?m)^struct (\w+) \{\n((?:    .*\n)*?)\};', text)}
    kinds = dict((n, t) for t, n in re.findall(r'\b(unk_\w+)\* (\w+)(?=[,);]| =)', body))
    kinds.update((n, t) for t, n in re.findall(r'(?m)^    (unk_\w+) (\w+);$', body))

    def owner(path):
        """The record that has the last member of a path."""
        names = re.split(r'->|\.', path)
        t = kinds.get(names[0])
        for n in names[1:-1]:
            t = records.get(t, {}).get(n[2:], '').rstrip('* ')
        return t if t in records else None

    want = {}
    for kind, path in re.findall(rf'\*\((?:const )?({"|".join(COLUMNS)})\*\)&({PATH})\b', body):
        tag = owner(path)
        low = int(path.rsplit('f_', 1)[1], 16)
        if tag and len(COLUMNS[kind]) > len(COLUMNS.get(want.get((tag, low)), '')):
            want[tag, low] = kind
    place = {}
    for (tag, low), kind in sorted(want.items()):
        cols = COLUMNS[kind]
        old = ''.join(f'    vec f_{low + 16 * k:x};\n' for k in range(len(cols)))
        at = re.search(rf'(?m)^struct {tag} \{{\n(?:    .*\n)*?(?={old})', text)
        if not at:
            continue
        text = text[:at.end()] + f'    {kind} f_{low:x};\n' + text[at.end() + len(old):]
        for k, c in enumerate(cols):
            place[tag, low + 16 * k] = (low, c, kind)
    if not place:
        return text

    def sub(m):
        cast, path = m.group(1), m.group(2)
        head, low = path.rsplit('f_', 1)
        p = place.get((owner(path), int(low, 16)))
        if p is None:
            return m.group()
        if cast:
            kind = re.search(r'(\w+)\*', cast).group(1)
            c = '' if kind == p[2] else p[1][:-2] if kind == 'hk_col' else '.r' if (kind, p[2]) == ('hk_mat3', 'hk_mat4') and p[1] == '.r.c0.v' else None
            return m.group() if c is None else f'{head}f_{p[0]:x}{c}'
        return f'{head}f_{p[0]:x}{p[1]}'
    return re.sub(rf'(\*\((?:const )?(?:{"|".join(COLUMNS)})\*\)&)?\b({PATH})\b(?!->)', sub, text)


def typed(text):
    """Parameters used only as a whole matrix (transform, quaternion) as
    references, element [i] of an array of them, and the result by value
    (fn_00b7a988, fn_00be97a0)."""
    text = re.sub(r'\*\((?:const )?(vm_mat4|hk_mat3|hk_mat4)\*\)&FIELD\(vec, \(int\)\((a\d+)\) \+ \(int\)\(\(\(u32\)\((\w+)\) << 6\) \+ (\d+)\), 0\)',
                  r'((rec_\1_\4*)(\2))->m[\3]', text)
    out, i = [], 0                           # *(vm_mat4*)&FIELD(vec, p + 160, 0): a member of what p points to
    for m in re.finditer(r'\*\((?:const )?(vm_mat4|hk_mat3|hk_mat4|hk_col)\*\)&FIELD\(', text):
        end, args = _args(text, m.end() - 1)
        if m.start() < i or end is None or len(args) != 3:
            continue
        low, base = int(args[2]), args[1]
        b = re.fullmatch(r'(.*) \+ (\d+)', base)
        if b and b.group(1).count('(') == b.group(1).count(')'):
            low, base = low + int(b.group(2)), b.group(1)
        out.append(text[i:m.start()] + (f'((rec_{m.group(1)}_{low}*)({base}))->m[0]' if low else f'(*({m.group(1)}*)({base}))'))
        i = end + 1
    text = ''.join(out) + text[i:]
    records = sorted(set(re.findall(r'\(rec_((?:vm|hk)_\w+?)_(\d+)\*\)', text)))
    lines = text.split('\n')
    heads = [k for k, x in enumerate(lines) if re.match(r'\S.* fn_[0-9a-f]{8}\(.*\) \{$', x)]
    if len(heads) != 1:
        return text
    h = heads[0]
    head, body = lines[h], '\n'.join(lines[h + 1:])
    for kind, low in records:                # r3 left holding the element's address: void
        m = re.search(rf'\n    return \(void\*\)\(\(int\)\((a\d+)\) \+ \(int\)\(\(\(u32\)\(a\d+\) << 6\) \+ {low}\)\);(?=\n\}})', body)
        if m and len(re.findall(r'^ +return\b', body, re.M)) == 1 and head.startswith('void* '):
            head, body = 'void ' + head[6:], body[:m.start()] + body[m.end():]
    for kind, low in records:
        lines.insert(h, f'struct rec_{kind}_{low} {{ char pad[{low}]; {kind} m[4]; }};')
        h += 1
        for n in set(re.findall(rf'\(\(rec_{kind}_{low}\*\)\((a\d+)\)\)', body)):
            if len(re.findall(rf'\b{n}\b', body)) == body.count(f'((rec_{kind}_{low}*)({n}))'):
                body = body.replace(f'((rec_{kind}_{low}*)({n}))', n)
                head = re.sub(rf'\b(?:int|void\*|u32) {n}\b', f'rec_{kind}_{low}* {n}', head)
    for tag, n in re.findall(r'(unk_\w+)\* (a\d+)(?=[,)])', head):
        whole = re.compile(rf'\*\((?:const )?(vm_mat4|hk_mat3|hk_mat4|hk_col)\*\)&(?:{n}->f_0|\(\(vec\*\)\(&{n}->f_0\)\)\[0\])(?!\w)')
        kinds = set(whole.findall(body))
        rest = whole.sub('', body)
        back = len(re.findall(rf'^ +return (?:\(\w+\*?\))?\(?{n}\)?;$', rest, re.M))
        uses = len(re.findall(rf'\b{n}\b', rest)) - back
        if len(kinds) != 1 or uses:
            continue
        kind = kinds.pop()
        written = re.search(rf'^ +{whole.pattern} = ', body, re.M) or re.search(rf'&\*\({kind}\*\)&(?:\(\(vec\*\)\(&)?{n}->', body) \
            or kind.startswith('hk_') and re.search(rf'(?<!const )\*\({kind}\*\)&(?:\(\(vec\*\)\(&)?{n}->', body)
        if back:
            pair = re.compile(rf'^( +){whole.pattern} = (.*);\n +return (?:\(\w+\*?\))?\(?{n}\)?;$', re.M)
            count = len(pair.findall(body))
            if n != 'a0' or not count or len(whole.findall(body)) != count or len(re.findall(r'^ +return\b', body, re.M)) != count:
                continue
            body = pair.sub(lambda m: f'{m.group(1)}return {m.group(3)};', body)
            head = re.sub(rf'^\S.*? (fn_\w+)\({tag}\* {n}(?:, )?', rf'{kind} \1(', head)
        else:
            body = whole.sub(n, body)
            head = head.replace(f'{tag}* {n}', f'{"" if written else "const "}{kind}& {n}')
    lines[h:] = [head, body]
    return '\n'.join(lines)


def shapes(text):
    """[(name, code)]: the code as lifted with the helpers, and its other forms."""
    base = elements(text)
    out = [('lib', base)]
    if base != text and re.search(r'^ +vec4 |^ +hf\d', base, re.M):
        r = tidy_vectors(base, True)
        if r != base:
            out.append(('libj', r))
    for name, f in (('bool', hk_bool), ('void', no_result)):
        r = f(base)
        if r and r != base:
            out.append((name, r))
    for name, x in list(out):
        r = in_place(x)
        if r != x:
            out.append((name + '+=', r))
    from permute import struct_return
    for name, x in list(out):
        r = copies(products(quaternion_matrices(rotation_products(x))))
        if r != x:
            out.append(('m' if name == 'lib' else name + 'm', r))
    for name, x in list(out):
        try:
            r = struct_return(x)
        except Exception:
            r = None
        if r and r != x:
            out.append((name + 'r', r))
    for name, x in list(out):
        r = same_variable(x)
        if r != x:
            out.append((name + 's', r))
    for name, x in list(out):
        r = direct_loads(x)
        if r != x:
            out.append((name + 'd', r))
    for name, x in list(out):
        r = columns(x)
        if r != x:
            out.append((name + 'c', r))
    for name, x in list(out):
        r = typed(x)
        if r != x:
            out.append((name + 'y', r))
    for name, x in list(out):
        r = copied(x)
        if r != x:
            out.append((name + 'C', r))
    for name, x in list(out):
        r = in_target(x)
        if r != x:
            out.append((name + 't', r))
    for name, x in list(out):
        r = in_memory(x)
        if r != x:
            out.append((name + '*', r))
    for name, x in list(out):
        for k, every in (('=', False), ('==', True)):
            r = reuse(x, every)
            if r != x:
                out.append((name + k, r))
    texts = {}
    for name, x in out:
        texts.setdefault(x, name)
    return [(name, x) for x, name in texts.items()]
