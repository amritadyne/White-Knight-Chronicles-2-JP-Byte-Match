p='tools/forms.py'; s=open(p).read()
new=r'''_OF_CAST = re.compile(r'\((?:int|u32|u16|u8|short|void\*|char\*|unsigned int|unk_\w+\*|srec_\w+\*)\)')


def _bare(x):
    """x without casts and brackets, to compare two texts of one value."""
    return re.sub(r'[()\s]', '', _OF_CAST.sub('', x))


def _strip_ends(ls):
    return [y.strip() for y in ls]


def outer_fors(decls, code):
    """[code]: a counted loop in either shape GCC turns it into,
    `if (N) { i = 0; do { ..; i++; p += K; } while (N != i); }` and
    `for (;;) { ..; if (i + 1 == N) break; i++; p += K; }`, as
    for (i = 0; i < N; i++, p += K) for any N that is the same text in the
    guard and the test (fn_004304e0). Innermost loops first, then all."""
    def one(code, skip, kind):
        """The skip-th loop that has this shape rewritten, or None."""
        lines = code.split('\n')
        seen = 0
        for h, x in sorted(enumerate(lines), key=lambda t: -(len(t[1]) - len(t[1].lstrip()))):
            m = re.fullmatch(r'( +)(do|for \(;;\)) \{', x)
            if not m:
                continue
            pad = m.group(1)
            e = next((k for k in range(h + 1, len(lines)) if lines[k].startswith(pad + '}')), None)
            if e is None:
                continue
            step = re.compile(rf'^{pad}    (v\d+) = \(?.*$')
            t, steps = e, []
            while t > h + 1 and (q := re.fullmatch(rf'{pad}    (v\d+) = (.*);', lines[t - 1])) and re.fullmatch(rf'{q.group(1)}\+-?\d+', _bare(q.group(2))):
                steps.insert(0, (q.group(1), int(_bare(q.group(2)).split('+')[1]), lines[t - 1]))
                t -= 1
            while t > h + 1 and (q := re.fullmatch(rf'{pad}    (srec_\w+\*? )?(v\d+)\+\+;', lines[t - 1])):
                steps.insert(0, (q.group(2), 'pp', lines[t - 1]))
                t -= 1
            ones = [v for v, k, _ in steps if k == 1]
            if not ones:
                continue
            final = []
            if m.group(2) == 'do':
                c = re.fullmatch(rf'{re.escape(pad)}\}} while \((.*) (!=|<|>) (.*)\);', lines[e])
                if not c:
                    continue
                a, b = _bare(c.group(1)), _bare(c.group(3))
                i, n = (a, c.group(3)) if a in ones else (b, c.group(1)) if b in ones else (None, None)
            else:
                if t - 1 <= h or lines[t - 1] != pad + '    }':
                    continue
                g = next((k for k in range(t - 2, h, -1) if lines[k].startswith(pad + '    if (')), None)
                c = g and re.fullmatch(rf'{pad}    if \((.*) == (.*)\) \{{', lines[g])
                if not c or lines[t - 2].strip() != 'break;':
                    continue
                a, b = _bare(c.group(1)), _bare(c.group(2))
                i, n = next(((v, c.group(2)) for v in ones if a == v + '+1'), next(((v, c.group(1)) for v in ones if b == v + '+1'), (None, None)))
                final = [y[8:] for y in lines[g + 1:t - 2] if i is None or not re.match(rf' *{i} = ', y)]
                t = g
            if i is None or i in _bare(n):
                continue
            first, init = h, []
            while first > 0 and re.fullmatch(rf'{pad}\w+ = .*;', lines[first - 1]):
                first -= 1
                init.insert(0, lines[first])
            zero = next((y for y in init if re.match(rf' *{i} = ', y)), None)
            if zero is None or _bare(zero.split(' = ', 1)[1].rstrip(';')) != '0':
                continue
            if seen < skip:
                seen += 1
                continue
            nn = _bare(n)
            for y in init:                             # the bound kept in a local of its own
                if nn == y.split(' = ')[0].strip() and len(re.findall(rf'\b{nn}\b', code)) <= 3:
                    pass
            up = first - 1
            q = re.fullmatch(rf'{pad[4:]}if \((.*) (!=|>) (.*)\) \{{', lines[up]) if len(pad) > 4 and up > 0 else None
            guard = q is not None and _bare(q.group(1)) == nn and _bare(q.group(3)) == '0'
            sign = 'int' if q is not None and guard and q.group(2) == '>' and '(u32)' not in q.group(1)[:5] else 'u32'
            if kind == 1:
                sign = 'int' if sign == 'u32' else 'u32'
            op = '!=' if kind == 2 else '<'
            more = [y for v, k, y in steps if v != i]
            inc = f'{i}++' + ''.join(', ' + y.strip().rstrip(';') for y in more) if kind != 3 else f'{i}++'
            head = f'{pad}for ({i} = 0; ({sign})({i}) {op} ({sign})({n}); {inc}) {{'
            body = lines[h + 1:t] + (more if kind == 3 else [])
            new = [y for y in init if y is not zero] + [head] + body + [pad + '}'] + [pad + y.strip() for y in final]
            if not guard:
                return '\n'.join(lines[:first] + new + lines[e + 1:])
            c2 = next((k for k in range(e + 1, len(lines)) if lines[k].startswith(pad[4:] + '}')), None)
            if c2 is None:
                return None
            post, stop, other = lines[e + 1:c2], c2 + 1, []
            if lines[c2] == pad[4:] + '} else {':
                c3 = next((k for k in range(c2 + 1, len(lines)) if lines[k] == pad[4:] + '}'), None)
                if c3 is None:
                    return None
                other, stop = lines[c2 + 1:c3], c3 + 1
            elif lines[c2] != pad[4:] + '}':
                return None
            new = [y[4:] for y in new + (post or [])]
            if other and not post and not final:
                new += [y[4:] for y in other]
            return '\n'.join(lines[:up] + new + lines[stop:])
        return None
    out = []
    for kind in (0, 1, 3, 2):
        cur, n = code, 0
        while n < 6 and (nxt := one(cur, 0, kind)) is not None:
            cur, n = nxt, n + 1
            if n == 1 or n == 2:
                out.append(cur)
        if n > 2:
            out.append(cur)
    for skip in (1, 2):
        y = one(code, skip, 0)
        if y:
            out.append(y)
    return [c for c in dict.fromkeys(out) if c != code][:12]


def loop_conditions(decls, code):
    """[code]: `for (..; A; ..) { if (X == 0) { break; } ..` as
    for (..; A && X != 0; ..) (fn_001314a8), and `while (A) { if (B) break;`."""
    out = []
    flip = {'==': '!=', '!=': '==', '<': '>=', '>=': '<', '>': '<=', '<=': '>'}
    for m in re.finditer(r'(?m)^( +)for \(([^;\n]*); ([^;\n]+); ([^\n]*)\) \{\n((?:\1    if \(.* (?:==|!=|<|>|<=|>=) .*\) \{\n\1        break;\n\1    \}\n)+)', code):
        pad = m.group(1)
        conds = re.findall(r'if \((.*)\) \{', m.group(5))
        text = m.group(3)
        for c in conds:
            q = re.fullmatch(r'(.*) (==|!=|<=|>=|<|>) (.*?)', c)
            if q is None:
                break
            text += f' && {q.group(1)} {flip[q.group(2)]} {q.group(3)}'
        else:
            out.append(code[:m.start()] + f'{pad}for ({m.group(2)}; {text}; {m.group(4)}) {{\n' + code[m.end():])
            y = re.sub(r'\(int\)\(([\w>()+*, -]*?)\) != \(int\)\(0\)$', r'\1', text)
    return list(dict.fromkeys(out))[:8]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'outer_fors', 'loop_conditions',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals outer_fors loop_conditions",1); open(p,'w').write(s)
