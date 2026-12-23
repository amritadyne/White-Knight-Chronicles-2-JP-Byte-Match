p='tools/forms.py'; s=open(p).read().split('\n')
i=next(i for i,x in enumerate(s) if x.startswith("                        out.append((d, re.sub(rf'(?m)^    \\w+ {l}(?: __attr"))
s[i]=r"""                        y = re.sub(rf'(?m)^    \w+ {l}(?: __attribute__.*)?;\n', '', y)
                        out.append((d, re.sub(rf'(?m)^( +v\d+ = )\(int\)\(\(&{l}\)\);$', r'\1(int)(0);', y), k4))"""
open(p,'w').write('\n'.join(s))
