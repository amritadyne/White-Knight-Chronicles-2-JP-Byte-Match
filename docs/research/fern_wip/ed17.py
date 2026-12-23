p='tools/forms.py'; s=open(p).read()
new=r'''def enum_states(decls, code, calls, address):
    """[(decls, code)]: a word only ever set to constants declared an enum,
    which aliases no int: the loads around the store move past it
    (fn_00926b6c: m->state = ..)."""
    kind = f'state_{address:08x}'
    cells = {}
    for m in re.finditer(r'(?m)^ +((?:[^\n;=]*->|l\.)(f_[0-9a-f]+)|FIELD\((?:u32|int), [^\n]*?, (-?\d+)\)) = \((?:u32|int)\)\((-?\d+)\);$', code):
        cells.setdefault(('m', m.group(2)) if m.group(2) else ('c', m.group(1)), []).append(m)
    good = []
    for (k, n), ms in cells.items():
        if k == 'm':
            if not any(re.search(rf'\b(?:u32|int) {n};', d) for d in decls):
                continue
            stores = re.findall(rf'(?:->|\bl\.){n} = ([^;\n]+);', code)
            if any(not re.fullmatch(r'\((?:u32|int)\)\(-?\d+\)', x) for x in stores):
                continue
        good.append((k, n))
    out = []
    for fs in ([good] if good else []) + ([[g] for g in good][:6] if len(good) > 1 else []):
        d, c = [f'enum {kind} {{ {kind}_0, {kind}_n = 0x7fffffff }};'] + list(decls), code
        for k, n in fs:
            if k == 'm':
                d = [re.sub(rf'\b(?:u32|int) {n};', f'{kind} {n};', x) for x in d]
                c = re.sub(rf'((?:->|\bl\.){n} = )\((?:u32|int)\)', rf'\1({kind})', c)
                c = re.sub(rf'\(&\(([\w.>&()-]+)->{n}\)\)', r'(&(\1->' + n + '))', c)
            else:
                e = re.sub(r'^FIELD\((?:u32|int),', f'FIELD({kind},', n)
                c = re.sub(re.escape(n) + r' = \((?:u32|int)\)', lambda _: f'{e} = ({kind})', c)
        out.append((d, c))
    return out


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'enum_states',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals enum_states",1); open(p,'w').write(s)
