p='tools/forms.py'; s=open(p).read()
a=s.index("        orders = [rest[1:] + rest[:1] + last, rest[1:]"); b=s.index("        for o in orders:\n",a)
s=s[:a]+'''        # GCC lays the bodies out in the jump table's order, but for the one
        # it falls into, which depends on the source's: that one at every place.
        orders = []
        if groups[0] in last:                          # the default is the one
            orders += [last + rest, last + sorted(rest, key=key)]
            others, first = sorted(rest, key=key), None
        else:
            others, first = sorted(rest[1:], key=key), rest[0]
            for k in [len(others), len(others) - 1, len(others) - 2, 0] + list(range(1, len(others) - 2)):
                if 0 <= k <= len(others):
                    orders.append(others[:k] + [first] + others[k:] + last)
            orders += [others + last + [first], last + others + [first], last + others[:-1] + [first] + others[-1:]]
        orders += [last + sorted(rest, key=key), sorted(rest, key=key)[::-1] + last, rest[::-1] + last]
'''+s[b:]
s=s.replace("    return [c for c in dict.fromkeys(out) if c != code][:24]\n\n\ndef aligned_locals","    return [c for c in dict.fromkeys(out) if c != code][:24]\n\n\n@@def aligned_locals",1)
new=r'''def case_results(decls, code):
    """[code]: a function that is a switch returning a value from every case,
    with one result variable instead, set to the default's value before the
    switch, each case ending in break (fn_00826bd0); a switch of a u8's sum
    also cast to u8."""
    out = []
    casts = [code]
    for m in re.finditer(r'(?m)^ *switch \(\((\w+->f_\w+|FIELD\(u8, \w+, \d+\)) \+ (-?\d+)\)\) \{', code):
        casts.append(code[:m.start()] + m.group(0).replace('switch ((', 'switch ((u8)(') + code[m.end():])
    out += casts[1:]
    for c in casts:
        m = re.search(r'(?m)^( *)switch \(.*\) \{\n((?s:.*?))^\1\}\n', c)
        head = re.match(r'(int|u32|float|void\*|u8|u16|bool) fn_\w+\(.*\) \{\n', c)
        if not m or not head:
            continue
        rt, body = head.group(1), m.group(2)
        dflt = re.search(r'(?m)^ +default:\n +(?:return \([\w*]+\)|(v\d+) = \([\w*]+\))\((.*)\);\n(?: +break;\n)?', body)
        tail = re.search(r'^    return \([\w*]+\)\((.*)\);\n\}', c[m.end():], re.M)
        var = dflt.group(1) if dflt and dflt.group(1) else None
        first = dflt.group(2) if dflt else tail.group(1) if tail else None
        if first is None or not re.fullmatch(r'-?[\w.]+|\(-?[\w.]+\)|&?\(?g_\w+\)?', first) or re.match(r'v\d', first):
            continue
        if dflt:
            body = body.replace(dflt.group(0), '')
        body = re.sub(r'(?m)^( +)return \([\w*]+\)\((.*)\);\n', lambda q: f'{q.group(1)}res = ({rt})({q.group(2)});\n', body)
        if var:
            body = re.sub(rf'(?m)^( +){var} = ', r'\1res = ', body)
        rest = c[m.end():]
        rest = re.sub(r'(?m)^( *return \([\w*]+\))\(' + (var or re.escape(first)) + r'\);', r'\1(res);', rest)
        if not re.search(r'return .*\bres\b', rest):
            continue
        pre = c[head.end():m.start()]
        out.append(c[:head.end()] + f'    {rt} res = ({rt})({first});\n' + pre + c[m.start():m.start(2)] + body + c[m.end(2):m.end()] + rest)
        out.append(c[:head.end()] + f'    {rt} res;\n' + pre + f'{m.group(1)}res = ({rt})({first});\n' + c[m.start():m.start(2)] + body + c[m.end(2):m.end()] + rest)
    return [c for c in dict.fromkeys(out) if c != code][:8]


'''
s=s.replace("@@def aligned_locals",new+"def aligned_locals",1).replace("'aligned_locals',","'aligned_locals', 'case_results',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals case_results",1); open(p,'w').write(s)
