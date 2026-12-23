p='tools/forms.py'; s=open(p).read()
new=r'''def case_splits(decls, code):
    """[code]: case labels that share a body given one each, in the order of
    their values: GCC joins equal bodies, and lays them out by the first
    (fn_00039ba4). All of them, then each group alone."""
    out = []
    for m in re.finditer(r'^( *)switch \(.*\) \{\n((?s:.*?))^\1\}\n', code, re.M):
        pad, body = m.group(1), m.group(2)
        groups, head = [], True
        for l in body.split('\n')[:-1]:
            is_head = re.match(rf'{pad}(case -?\w+|default):', l) is not None
            if is_head and not head or not groups:
                groups.append([[], []])
            groups[-1][0 if is_head else 1].append(l)
            head = is_head
        if any(len(b) > 8 or not b or not re.fullmatch(r' +(break|return\b.*|goto .*);', b[-1]) for _, b in groups):
            continue
        many = [i for i, (h, _) in enumerate(groups) if len(h) > 1]
        if not many or sum(len(h) for h, _ in groups) > 40:
            continue
        for which in [many] + ([[i] for i in many[:4]] if len(many) > 1 else []):
            new = []
            for i, (h, b) in enumerate(groups):
                new += [([x], b) for x in h] if i in which else [(h, b)]

            def key(g):
                q = re.match(r' +case (-?\w+):', g[0][0])
                return int(q.group(1), 0) if q else 1 << 40
            new.sort(key=key)
            out.append(code[:m.start(2)] + '\n'.join(l for h, b in new for l in h + b) + '\n' + code[m.end(2):])
    return out[:10]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'case_splits',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals case_splits",1); open(p,'w').write(s)
