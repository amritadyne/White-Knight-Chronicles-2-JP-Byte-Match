p='tools/forms.py'; s=open(p).read()
new=r'''_FAR = r'(?:65536|131072|196608|262144|327680|393216|458752|524288|589824|655360|720896|786432|851968|917504|983040|1048576)'


def far_members(decls, code):
    """[(decls, code)]: a member more than 32 KB into its object. The machine
    adds the high half apart (`addis`); the source has one offset from the
    object's pointer (fn_000fa968, fn_000f9d1c)."""
    base = r'(?:\(int\)\((\w+)\)|\(char\*\)\(?(\w+)\)?|\(?(\w+)\)?)'
    y = re.sub(rf'FIELD\((\w+\*?), \(?{base} \+ ({_FAR})\)?, (-?\d+)\)',
               lambda m: f'FIELD({m.group(1)}, {m.group(2) or m.group(3) or m.group(4)}, {int(m.group(5)) + int(m.group(6))})', code)
    y = re.sub(rf'\(char\*\)\(+{base} \+ ({_FAR})\)+ \+ (-?\d+)(?=\))',
               lambda m: f'(char*)({m.group(1) or m.group(2) or m.group(3)}) + {int(m.group(4)) + int(m.group(5))}', y)
    y = re.sub(rf'\(int\)\((\w+)\) \+ ({_FAR})\b', r'(char*)(\1) + \2', y)
    if y == code:
        return []
    head, _, body = y.partition('\n')
    typed = re.sub(r'\b(?:long long|int|u32|u64|unsigned) (a0)(?=[,)])', r'char* \1', head)
    out = [(decls, y)]
    if typed != head:
        out.insert(0, (decls, typed + '\n' + body))
    # one struct inside it, written through its own pointer
    subs = [int(x) for x in re.findall(r'FIELD\(\w+\*?, a0, (\d+)\)', y)]
    whole = [int(x) for x in re.findall(r'\(char\*\)\(a0\) \+ (\d+)', y)]
    for d, c in list(out):
        for at in list(dict.fromkeys(whole + ([min(x for x in subs if x > 32767)] if any(x > 32767 for x in subs) else []))):
            near = [x for x in subs if at <= x < at + 256]
            if len(near) < 2:
                continue
            h, _, b = c.partition('\n')
            b = re.sub(r'FIELD\((\w+\*?), a0, (\d+)\)', lambda m: f'FIELD({m.group(1)}, x0, {int(m.group(2)) - at})' if at <= int(m.group(2)) < at + 256 else m.group(0), b)
            b = b.replace(f'(char*)(a0) + {at}', 'x0')
            z = h + f'\n    char* x0 = (char*)(a0) + {at};\n' + b
            out.append((d, z))
            v = re.sub(r'(?m)^    return \(void\*\)\(+x0\)+;\n', '', re.sub(r'\bvoid\* (?=fn_)', 'void ', z, count=1))
            if v != z:
                out.append((d, v))
    return out[:12]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'far_members',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals far_members",1); open(p,'w').write(s)
