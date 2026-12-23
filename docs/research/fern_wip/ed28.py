p='tools/forms.py'; s=open(p).read()
new=r'''def case_values(decls, code):
    """[code]: `switch ((x + K))`, the bias GCC takes off the lowest case,
    as switch (x) with the source's values; of a u8 or u16, whose sum wraps
    (fn_00b7748c: x + 127 is x - 0x81), the parameter typed so as well."""
    out = []
    for m in re.finditer(r'^( *)switch \(\((.*) \+ (-?\d+)\)\) \{\n((?s:.*?))^\1\}\n', code, re.M):
        pad, x, k, body = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        for mask, ty in ((None, None), (0xFF, 'u8'), (0xFFFF, 'u16')):
            if mask is None and k > 0 and not re.search(r'case -', body):
                pass
            val = lambda q: f'{q.group(1)}case {(int(q.group(2), 0) - k) & mask if mask else int(q.group(2), 0) - k}:'
            b = re.sub(rf'(?m)^({pad})case (-?\w+):', val, body)
            c = code[:m.start()] + f'{pad}switch ({x}) {{\n' + b + f'{pad}}}\n' + code[m.end():]
            out.append(c)
            if ty:
                out.append(c.replace(f'switch ({x}) {{', f'switch (({ty})({x})) {{', 1))
                if re.fullmatch(r'a\d+', x):
                    out.append(re.sub(rf'\b(?:int|u32|void\*) {x}\b', f'{ty} {x}', c, count=1))
    return [c for c in dict.fromkeys(out) if c != code][:12]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'case_values',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals case_values",1); open(p,'w').write(s)
