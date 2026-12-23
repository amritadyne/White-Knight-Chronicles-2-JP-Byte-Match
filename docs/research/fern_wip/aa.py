_AA_TOK = re.compile(r'\s*(0x[0-9a-fA-F]+|\d+\.\d*(?:e[-+]?\d+)?f?|\d+|[A-Za-z_]\w*|->|<<|>>|<=|>=|==|!=|&&|\|\||\+\+|--|.)', re.S)
_AA_BIN = {'*': 10, '/': 10, '%': 10, '+': 9, '-': 9, '<<': 8, '>>': 8, '<': 7, '>': 7, '<=': 7, '>=': 7, '==': 6, '!=': 6,
           '&': 5, '^': 4, '|': 3, '&&': 2, '||': 1}
_AA_TYPE = {'int', 'u8', 'u16', 'u32', 'u64', 's8', 's16', 's32', 's64', 'void', 'char', 'signed', 'unsigned', 'long', 'short',
            'float', 'double', 'vec', 'bool'}
_AA_SIZE = {'u8': 1, 's8': 1, 'u16': 2, 's16': 2, 'u32': 4, 's32': 4, 'int': 4, 'float': 4, 'void*': 4, 'char*': 4, 'u64': 8,
            's64': 8, 'double': 8, 'vec': 16, 'long long': 8, 'signed char': 1, 'short': 2, 'unsigned long long': 8, 'bool': 1}


def _aa_parse(text):
    """The syntax tree of a lifted expression, or None: nodes are (kind,
    start, end, ...) with offsets into text; kinds bin, cast, un, leaf."""
    toks, pos = [], 0
    while pos < len(text):
        m = _AA_TOK.match(text, pos)
        if not m:
            break
        toks.append((m.group(1), m.start(1), m.end(1)))
        pos = m.end()
    toks.append(('', len(text), len(text)))
    p = [0]

    def close(i):
        depth = 0
        while i < len(toks) - 1:
            if toks[i][0] in '([' and toks[i][0]:
                depth += 1
            elif toks[i][0] in ')]' and toks[i][0]:
                depth -= 1
                if depth == 0:
                    return i
            i += 1
        raise ValueError

    def primary():
        t, s, e = toks[p[0]]
        if t in ('-', '~', '!', '&', '*'):
            p[0] += 1
            x = primary()
            return ('un', s, x[2], t, x)
        if t == '(':
            j = close(p[0])
            inner = [x[0] for x in toks[p[0] + 1:j]]
            after = toks[j + 1][0]
            words = [x for x in inner if x != '*']
            if inner and all(re.fullmatch(r'[A-Za-z_]\w*', x) for x in words) and words \
                    and (words[0] in _AA_TYPE or inner[-1] == '*') and (after == '(' or re.match(r'\w|-$|~|&$|\*$', after)):
                p[0] = j + 1
                x = primary()
                return ('cast', s, x[2], text[toks[p[0] - 1][1]:0] or ' '.join(words) + '*' * inner.count('*'), x)
            p[0] += 1
            x = binary(0)
            if p[0] != j:
                raise ValueError
            p[0] += 1
            node = ('par', s, toks[j][2], x)
        elif re.match(r'[\w.]', t):
            p[0] += 1
            node = ('leaf', s, e)
        else:
            raise ValueError
        while toks[p[0]][0] in ('->', '.', '(', '['):
            if toks[p[0]][0] in ('->', '.'):
                p[0] += 2
            else:
                p[0] = close(p[0]) + 1
            node = ('leaf', s, toks[p[0] - 1][2])
        return node

    def binary(least):
        left = primary()
        while _AA_BIN.get(toks[p[0]][0], -1) > least:
            op = toks[p[0]][0]
            p[0] += 1
            right = binary(_AA_BIN[op])
            left = ('bin', left[1], right[2], op, left, right)
        return left
    try:
        node = binary(0)
    except (ValueError, IndexError):
        return None
    return node if toks[p[0]][0] == '' else None


def _aa_strip(n):
    while n[0] == 'par' or n[0] == 'cast' and n[3] in ('int', 'u32'):
        n = n[-1]
    return n


def _aa_int(text, n):
    n = _aa_strip(n)
    if n[0] == 'un' and n[3] == '-':
        v = _aa_int(text, n[4])
        return None if v is None else -v
    t = text[n[1]:n[2]]
    return int(t, 0) if n[0] == 'leaf' and re.fullmatch(r'0x[0-9a-fA-F]+|\d+', t) else None


def _aa_linear(text, n, k=1):
    """(constant, [(scale, index text)]) of an integer expression, modulo 2**32."""
    n = _aa_strip(n)
    v = _aa_int(text, n)
    if v is not None:
        return v * k, []
    if n[0] == 'bin':
        op, a, b = n[3], n[4], n[5]
        if op in '+-':
            c1, t1 = _aa_linear(text, a, k)
            c2, t2 = _aa_linear(text, b, k if op == '+' else -k)
            return c1 + c2, t1 + t2
        v = _aa_int(text, b)
        if op == '*' and v is not None and v > 0:
            return _aa_linear(text, a, k * v)
        if op == '<<' and v is not None:
            return _aa_linear(text, a, k << v)
        if op == '&' and v is not None:
            i = _aa_strip(a)
            if i[0] == 'bin' and i[3] == '<<':
                s = _aa_int(text, i[5])
                m = {0xff: 'u8', 0xffff: 'u16'}.get((v & 0xffffffff) >> s) if s is not None else None
                x = _aa_strip(i[4]) if m else None
                if m and (v & ((1 << s) - 1)) == 0:
                    return 0, [(k << s, f'({m})({text[x[1]:x[2]]})')]
            m = {0xff: 'u8', 0xffff: 'u16'}.get(v)
            if m:
                return 0, [(k, f'({m})({text[i[1]:i[2]]})')]
    return 0, [(k, f'(int)({text[n[1]:n[2]]})')]


def _aa_nodes(code):
    """[(start, end, type or None, base text, linear index, K2)]: the FIELD
    accesses of code whose address is a base plus a scaled index, and the
    addresses (char*)B + (int)(E) standing alone (type None)."""
    out = []
    for m in re.finditer(r'\bFIELD\(', code):
        try:
            j = _close(code, m.end() - 1)
        except Exception:
            continue
        if not j:
            continue
        args = _top_split(code[m.end():j - 1])
        if len(args) != 3 or not args[2].strip().isdigit():
            continue
        r = _aa_addr(args[1])
        if r:
            out.append((m.start(), j, args[0].strip(), r[0], r[1], r[2], int(args[2])))
    spans = [(a, b) for a, b, *_ in out]
    for m in re.finditer(r'\((?:void|char)\*\)\((?=\(char\*\)|\(int\)\()', code):
        j = _close(code, m.end() - 1)
        if not j or any(a <= m.start() < b for a, b in spans):
            continue
        r = _aa_addr(code[m.end():j - 1])
        if r and not re.search(r'\bFIELD\(', code[m.end():j - 1]):
            out.append((m.start(), j, None, r[0], r[1], r[2], 0))
    return out


def _aa_addr(text):
    """(base text, constant, terms) of base + scaled index, or None."""
    n = _aa_parse(text)
    if n is None:
        return None
    while n[0] == 'par' or n[0] == 'cast' and n[3] in ('int', 'u32', 'void*', 'char*'):
        n = n[-1]
    if n[0] != 'bin' or n[3] != '+':
        return None
    a, b = n[4], n[5]
    for base, off in ((a, b), (b, a)):
        x = base
        while x[0] == 'par' or x[0] == 'cast' and x[3] in ('int', 'u32', 'void*', 'char*'):
            x = x[-1]
        if x[0] != 'leaf' and not (x[0] == 'un' and x[3] == '&') or _aa_int(text, x) is not None:
            continue
        c, terms = _aa_linear(text, off)
        if terms and all(k > 0 for k, _ in terms):
            if len(terms) == 1 and terms[0][0] == 1 and base is a and _aa_strip(b)[0] == 'leaf' and c == 0 and False:
                continue
            return text[x[1]:x[2]], c, terms
    return None


def _aa_start(items, stride, least):
    """The start of a record array holding every access (K1, K2, size), with
    GCC's split of each: the 16-byte part of the array's and the member's
    offsets in the index, the rest in the displacement."""
    low = min(k1 + k2 for k1, k2, _ in items)
    high = max(k1 + k2 + s for k1, k2, s in items)
    best = None
    for s in range(low, max(-1, high - stride - 1), -1):
        if s % least:
            continue
        if best is None:
            best = s
        if all((s & ~15) + ((k1 + k2 - s) & ~15) == k1 for k1, k2, z in items if z):
            return s
    return best


def addr_arrays(decls, code):
    """[(decls, code)]: every access FIELD(T, B + (scaled index + K1), K2)
    written as an element of a member array, ((S*)(B))->x[i][j].v: one
    dimension per scale (each a multiple of the next), the innermost record
    holding the members read at that stride. GCC sign-extends such an index
    and adds the base in 64 bits (extsw; add), with the 16-byte part of the
    members' offsets in the index and the rest in the displacement; a
    struct inside another adds the two rests, so K2 can be 16 or more
    (fn_00577488, fn_0039a2a8). The integer sum of the lift is added in 32
    bits instead (add; clrldi). Accesses alone, then with the addresses;
    int parameters used as a base kept, or taken as void*."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    nodes = _aa_nodes(code)
    if not nodes:
        return []
    out = []
    for mode in (0, 1):
        use = [n for n in nodes if n[2] in _AA_SIZE or (mode and n[2] is None)]
        if mode and len(use) == sum(n[2] in _AA_SIZE for n in nodes):
            break
        groups = {}
        for n in use:
            terms = {}
            for k, t in n[5]:
                terms.setdefault(k, []).append(t)
            scales = tuple(sorted(terms, reverse=True))
            if any(a % b for a, b in zip(scales, scales[1:])) or scales[0] > 1 << 20:
                continue
            groups.setdefault((n[3], scales), []).append((n, [' + '.join(terms[s]) for s in scales]))
        new, edits, n_ = list(decls), [], 0
        bases = set()
        for (base, scales), items in groups.items():
            last = scales[-1]
            acc = [(n[4], n[6], _AA_SIZE.get(n[2], 0)) for n, _ in items]
            if min(k1 + k2 for k1, k2, _ in acc) < 0:
                continue
            dims = ''.join(f'[{a // b}]' for a, b in zip(scales, scales[1:]))
            plain = all(z in (0, last) for *_, z in acc) and len({n[2] for n, _ in items if n[2]}) <= 1
            if plain:
                # an array of T: one struct per offset
                sub = {}
                for it in items:
                    sub.setdefault(it[0][4] + it[0][6], []).append(it)
                for k, its in sub.items():
                    n = next((i[0] for i in its if i[0][2]), None)
                    t = n[2] if n else {1: 'u8', 2: 'u16', 4: 'u32', 8: 'u64'}.get(last)
                    if t is None:
                        continue
                    k1, k2 = (n[4], n[6]) if n else (k & ~15, k & 15)
                    name = f'aa_{m0.group(1)}_{n_}'
                    n_ += 1
                    split = next((s for s in range(k - (k % last), -1, -last) if (s & ~15) + ((k - s) & ~15) == k1), None) \
                        if k & ~15 != k1 else None
                    pad = lambda v, w: f'char p{w}[{v}]; ' if v else ''
                    if split is None:
                        new.append(f'struct {name} {{ {pad(k, 0)}{t} x[1]{dims}; }};')
                        path = 'x'
                    else:
                        new.append(f'struct {name} {{ {pad(split, 0)}struct {{ {pad(k - split, 1)}{t} x[1]{dims}; }} s; }};')
                        path = 's.x'
                    for n, idx in its:
                        ref = f'(({name}*)({base}))->{path}' + ''.join(f'[{i}]' for i in idx)
                        edits.append((n[0], n[1], f'({ref})' if n[2] else f'(void*)(&{ref})'))
                    bases.add(base)
                continue
            real = [a for a in acc if a[2]] or acc
            least = min(4, last & -last)
            s = _aa_start(real, last, least)
            if s is None:
                continue
            fields = {}
            for n, _ in items:
                if n[2]:
                    fields.setdefault(n[4] + n[6] - s, n[2])
            body, at, bad = [], 0, False
            for o in sorted(fields):
                if o < at or o + _AA_SIZE[fields[o]] > last:
                    bad = True
                    break
                if o > at:
                    body.append(f'char q{at}[{o - at}];')
                body.append(f'{fields[o]} f{o};')
                at = o + _AA_SIZE[fields[o]]
            if bad or any(n[2] and fields[n[4] + n[6] - s] != n[2] for n, _ in items):
                continue
            if at < last:
                body.append(f'char q{at}[{last - at}];')
            name = f'aa_{m0.group(1)}_{n_}'
            n_ += 1
            new.append(f'struct {name} {{ ' + (f'char p0[{s}]; ' if s else '') + 'struct { ' + ' '.join(body) + f' }} x[1]{dims}; }};')
            for n, idx in items:
                ref = f'(({name}*)({base}))->x' + ''.join(f'[{i}]' for i in idx)
                if n[2]:
                    edits.append((n[0], n[1], f'({ref}.f{n[4] + n[6] - s})'))
                elif n[4] + n[6] == s:
                    edits.append((n[0], n[1], f'(void*)(&{ref})'))
                elif n[4] + n[6] - s in fields:
                    edits.append((n[0], n[1], f'(void*)(&{ref}.f{n[4] + n[6] - s})'))
            bases.add(base)
        # an access inside another's index or base: the inner ones stay
        edits.sort()
        keep, end = [], -1
        for e in edits:
            if e[0] >= end:
                keep.append(e)
                end = e[1]
        if not keep:
            continue
        text = code
        for a, b, r in reversed(keep):
            text = text[:a] + r + text[b:]
        first, rest = text.split('\n', 1)
        typed = first
        for b in bases:
            if re.fullmatch(r'a\d', b):
                typed = re.sub(rf'\bint {b}\b', f'void* {b}', typed)
        if typed != first:
            out.append((new, typed + '\n' + rest))
        out.append((new, text))
    return out
