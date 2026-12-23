p='tools/forms.py'; s=open(p).read()
new=r'''def case_orders(decls, code):
    """[code]: a switch's cases in another order. The lift has them as laid
    out; GCC puts a body it falls into from the jump table first, often the
    source's last one (fn_0049d530), or lays out short ones backwards."""
    out = []
    for m in re.finditer(r'^( *)switch \(.*\) \{\n((?s:.*?))^\1\}\n', code, re.M):
        pad, body = m.group(1), m.group(2)
        groups, head = [], True
        for l in body.split('\n')[:-1]:
            is_head = re.match(rf'{pad}(case -?\w+|default):', l) is not None
            if is_head and not head or not groups:
                groups.append([])
            groups[-1].append(l)
            head = is_head
        if not 2 <= len(groups) <= 24 or any(not re.fullmatch(r' +(break|return\b.*|goto .*);', g[-1]) for g in groups):
            continue
        last = [g for g in groups if g[0].strip() == 'default:']
        rest = [g for g in groups if g not in last]

        def key(g):
            q = re.match(r' +case (-?\w+):', g[0])
            return int(q.group(1), 0) if q else 1 << 40
        orders = [rest[1:] + rest[:1] + last, rest[1:] + last + rest[:1], rest[::-1] + last, sorted(rest, key=key) + last,
                  last + rest, last + rest[1:] + rest[:1], last + rest[::-1], rest[-1:] + rest[:-1] + last,
                  sorted(rest, key=key)[::-1] + last]
        if len(rest) <= 3:
            orders += [list(o) + last for o in itertools.permutations(rest)]
            orders += [last + list(o) for o in itertools.permutations(rest)]
        for o in orders:
            out.append(code[:m.start(2)] + '\n'.join(l for g in o for l in g) + '\n' + code[m.end(2):])
    return [c for c in dict.fromkeys(out) if c != code][:24]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'case_orders',",1)
if not s.count('\nimport itertools'): s=s.replace("\nimport re\n","\nimport itertools\nimport re\n",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals case_orders",1); open(p,'w').write(s)
