p='tools/forms.py'; s=open(p).read()
new=r'''def switch_guards(decls, code):
    """[code]: `if ((u32)(X) > N) return; switch (X)`, the bounds check of a
    switch whose default only returns, left to GCC (fn_00212c04); its cases'
    `return;` as a break as well."""
    out = []
    for m in re.finditer(r'^( +)if \(\(u32\)\((.*)\) > \(u32\)\(\d+\)\) \{\n +return;\n\1\}\n(\1switch \()', code, re.M):
        out.append(code[:m.start()] + code[m.start(3):])
    for m in re.finditer(r'^( *)(?:\} else )?if \(\(u32\)\((.*)\) <= \(u32\)\(\d+\)\) \{\n( +switch \((?s:.*?)^\1    \}\n)\1\}\n', code, re.M):
        out.append(code[:m.start()] + re.sub(r'(?m)^    ', '', m.group(3)) + code[m.end():])
    for c in [code] + out[:2]:
        d = re.sub(r'\n +return;(\n +break;)', r'\1', c)
        if d != c:
            out.append(d)
            out.append(re.sub(r'\n +default:\n +break;(?=\n +\}\n\}$)', '', d))
    return [c for c in dict.fromkeys(out) if c != code][:8]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'switch_guards',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals switch_guards",1); open(p,'w').write(s)
