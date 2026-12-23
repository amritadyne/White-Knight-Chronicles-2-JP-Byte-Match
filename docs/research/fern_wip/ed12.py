p='tools/forms.py'; s=open(p).read()
new=r'''def bool_reads(decls, code):
    """[(decls, code)]: bytes the code tests (and sets to 0 or 1 at most)
    declared bool: members, FIELD(u8, ..) and ((u8*)p)[n]. A u8 may alias
    anything, so its load waits for the stores before it; a bool's does not
    (fn_0050aafc)."""
    test = r' (?:==|!=) (?:\(int\)\()?[01]\b'
    cells = {}
    for m in re.finditer(r'(?:->|\bl\.)(f_[0-9a-f]+)\b', code):
        cells.setdefault(('m', m.group(1)), []).append(m)
    for m in re.finditer(r'FIELD\(u8, [^;{}]*?, (-?\d+)\)|\(\(u8\*\)\((?:[^()]|\([^()]*\))*\)\)\[\d+\]', code):
        cells.setdefault(('c', m.group(0)), []).append(m)
    good = []
    for (k, n), ms in cells.items():
        if k == 'm' and not any(re.search(rf'\bu8 {n};', d) for d in decls):
            continue
        reads = 0
        for m in ms:
            tail = code[m.end():m.end() + 24]
            if re.match(r'\)* = \(u8\)\([01]\);', tail):
                continue
            if not re.match(rf'\)*{test}|\)* (?:&&|\|\|)|\)+ \{{', tail):
                break
            reads += 1
        else:
            if reads:
                good.append((k, n))
    if not good:
        return []
    out = []
    for fs in [good] + ([[g] for g in good][:6] if len(good) > 1 else []):
        d, c = list(decls), code
        for k, n in fs:
            if k == 'm':
                d = [re.sub(rf'\bu8 {n};', f'bool {n};', x) for x in d]
            else:
                c = c.replace(n, n.replace('FIELD(u8,', 'FIELD(bool,', 1).replace('((u8*)', '((bool*)', 1))
        out.append((d, c))
    return out


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'bool_reads',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals bool_reads",1); open(p,'w').write(s)
