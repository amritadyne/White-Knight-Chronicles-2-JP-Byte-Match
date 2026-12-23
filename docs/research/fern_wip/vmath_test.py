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

COMMUTE = {'add', 'and', 'or', 'xor', 'max', 'min', 'cmpeq', 'cmpequw', 'adduwm', 'nor'}

PATTERNS = {
    'dot3': ('a b', '''r = madd(sld8(a), sld8(b), madd(sld4(a), sld4(b), madd(a, b, 0)))'''),
    'dot4': ('a b', '''r = madd(sld12(a), sld12(b), madd(sld8(a), sld8(b), madd(sld4(a), sld4(b), madd(a, b, 0))))'''),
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


PARTS = {'sinf4_of': ('sincosf4', 0), 'cosf4_of': ('sincosf4', 1)}       # helpers with two results
HELPERS = [n for n in PATTERNS if n not in PARTS] + ['sincosf4', 'hk_elem', 'vadd_to', 'vsub_to', 'vmul_to', 'hkBool']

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
    elif p[0] in ('madd', 'nmsub'):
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
    if v.node is None:
        return None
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
    """A vector stored in a local and read as floats: hk_elem (fn_00da0504)."""
    m = re.search(r'^ +(?:unk_\w+_l l|char l\[\d+\] __attribute__\(\(aligned\(\d+\)\)\));\n', text, re.M)
    if not m:
        return text
    head, body = text[:m.end()], text[m.end():]
    slots = {}
    for q in re.finditer(r'^( +)FIELD\(vec, \(?&l\)?, (\d+)\) = (.*);\n', body, re.M):
        slots.setdefault(int(q.group(2)), []).append(q)
    if not slots or any(len(q) != 1 for q in slots.values()):
        return text
    for off, (q,) in slots.items():
        reads = 0
        value = q.group(3)
        name = f'hv{off}'
        for k in range(4):
            at = off + 4 * k
            for r in (rf'\bl\.f_{at:x}(?:\.v_float)?\b(?! =)', rf'\bFIELD\(float, &l, {at}\)(?! =)'):
                body, n = re.subn(r, f'hk_elem({name}, {k})', body)
                reads += n
        if reads == 1:
            body = body.replace(q.group(0), '').replace(name, value)
        else:
            body = body.replace(q.group(0), f'{q.group(1)}vector float {name} = {value};\n')
    if re.search(r'\bl\b', body):
        return text
    return head[:m.start()] + body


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
    if any(not re.fullmatch(r' +return \(void\*\)\(\(?&?a\d(?:->\w+)?\)?\);', x) for x in re.findall(r'^ +return\b.*$', text, re.M)):
        return None
    text = re.sub(r'^void\* (fn_\w+\([^\n]*\) \{)$', r'void \1', text, flags=re.M)
    text = re.sub(r'^    return \(void\*\)[^\n]*\n(?=\})', '', text, flags=re.M)
    return re.sub(r'^( +)return \(void\*\)[^\n]*$', r'\1return;', text, flags=re.M)


CALL = re.compile(r'\b(?:' + '|'.join(HELPERS) + r')\b')


def shapes(text):
    """[(name, code)]: the code as lifted with the helpers, and its other forms."""
    base = elements(text)
    out = [('lib', base)]
    for name, f in (('bool', hk_bool), ('void', no_result)):
        r = f(base)
        if r and r != base:
            out.append((name, r))
    for name, x in list(out):
        r = in_place(x)
        if r != x:
            out.append((name + '+=', r))
    return out
