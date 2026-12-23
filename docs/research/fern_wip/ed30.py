p='tools/forms.py'; s=open(p).read()
new=r'''def single_copies(decls, code):
    """[code]: `vX = E;` whose only use is a plain copy `vY = (T)(vX);` a few
    lines on, assigned straight to vY (fn_004304e0); each alone, then all."""
    def one(c, skip):
        for m in re.finditer(r'(?m)^( +)(v\d+) = \([\w*]+\)\((v\d+)\);\n', c):
            x = m.group(3)
            uses = re.findall(rf'\b{x}\b', c)
            d = list(re.finditer(rf'(?m)^ +{x} = (.*);\n', c[:m.start()]))
            if len(uses) != 3 or len(d) != 1 or c[d[0].end():m.start()].count('\n') > 6 or not re.search(rf'(?m)^ +[\w*]+ {x};$', c):
                continue
            if skip:
                skip -= 1
                continue
            line = f'{m.group(1)}{m.group(2)} = {d[0].group(1)};\n'
            c = c[:d[0].start()] + c[d[0].end():m.start()] + line + c[m.end():]
            return re.sub(rf'(?m)^ +[\w*]+ {x};\n', '', c, count=1)
        return None
    out = [y for k in range(4) if (y := one(code, k))]
    cur, n = code, 0
    while n < 8 and (y := one(cur, 0)):
        cur, n = y, n + 1
    return list(dict.fromkeys(([cur] if n > 1 else []) + out))


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'single_copies',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals single_copies",1); open(p,'w').write(s)
