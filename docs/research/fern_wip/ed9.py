p='tools/forms.py'; s=open(p).read()
new=r'''def record_bases(decls, code):
    """[(decls, code)]: a member at base + index * size + constant, reached as
    a record of an array that starts at the base itself, stepped to the index
    first: ((R*)a0 + a2)[21].w[0] (fn_00b45e1c)."""
    pat = re.compile(r'FIELD\((\w+\*?), \(\(int\)\(\(u32\)\((\w+)\) << (\d+)\) \+ \(int\)\((\w+)\)\) \+ (\d+), (\d+)\)')
    ms = list(pat.finditer(code))
    if not ms or not all(m.group(1) in ('u32', 'int', 'float', 'void*') and 2 <= int(m.group(3)) <= 10 for m in ms):
        return []
    recs, out = set(), []

    def sub(whole):
        def r(m):
            size = 1 << int(m.group(3))
            off = int(m.group(5)) + int(m.group(6))
            t = m.group(1).replace('*', 'p')
            recs.add(f'struct rec_{t}_{size} {{ {m.group(1)} w[{size // 4}]; }};')
            cell = (f'(({m.group(4)}_)' if False else f'((rec_{t}_{size}*)({m.group(4)}) + (int)({m.group(2)}))')
            if whole:
                cell = f'((rec_{t}_{size}*)({m.group(4)}))'
                return f'{cell}[(int)({m.group(2)}) + {off // size}].w[{off % size // 4}]'
            return f'{cell}[{off // size}].w[{off % size // 4}]'
        return r
    for whole in (False, True):
        y = pat.sub(sub(whole), code)
        out.append((decls + sorted(recs), y))
    return out


'''.replace("(f'(({m.group(4)}_)' if False else f'((rec_{t}_{size}*)({m.group(4)}) + (int)({m.group(2)}))')","f'((rec_{t}_{size}*)({m.group(4)}) + (int)({m.group(2)}))'")
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'record_bases',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals record_bases",1); open(p,'w').write(s)
