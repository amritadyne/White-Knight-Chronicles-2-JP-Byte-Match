p='tools/forms.py'; s=open(p).read()
new=r'''def command_writes(decls, code):
    """[(decls, code)]: words written through a cursor that is moved on,
    `v = o->cur; o->cur = v + 8; v[..] = ..`, as graphics command lists are:
    u32* v = o->cur; v[0] = ..; v[1] = ..; o->cur += 2; the cursor a u32*, so
    that the words written may be the cursor itself (fn_00b45a30)."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    cell = r'(?:FIELD\((?:u32|void\*|char\*), (\w+), (\d+)\)|(\w+)->(\w+))'
    out = []
    for sort in (True, False):
        new, lines, done, i = list(decls), code.split('\n'), 0, 1
        while i < len(lines):
            m = re.fullmatch(rf'( +)(v\d+) = \((?:void\*|u32|int|char\*)\)\(+{cell}\)+;', lines[i])
            i += 1
            if not m:
                continue
            ind, v = m.group(1), m.group(2)
            base, off = (m.group(3), m.group(4)) if m.group(3) else (m.group(5), m.group(6))
            same = lambda t: re.sub(r'FIELD\((?:u32|void\*|char\*), ', 'FIELD(u32, ', t)
            name = f'FIELD(u32, {base}, {off})' if m.group(3) else f'{base}->{off}'
            end = next((k for k in range(i, len(lines)) if not lines[k].startswith(ind)), len(lines))
            adv = None
            for k in range(i, end):
                q = re.fullmatch(rf'{ind}{re.escape(name)} = \((?:u32|void\*|char\*|int)\)\(+(?:\(?(?:\(char\*\)|\(int\)|\(u32\))\(?)*(?:{re.escape(name)}|{v})\)* \+ (?:\(int\)\()?(\d+)\)*;', same(lines[k]))
                if q:
                    adv = k, int(q.group(1))
                    break
            if not adv or adv[1] % 4:
                continue
            uses = [k for k in range(i, end) if re.search(rf'\b{v}\b', lines[k]) and k != adv[0]]
            if not uses or not any(re.match(rf'{ind}FIELD\((?:u32|float|int|void\*), {v}, \d+\) = ', lines[k]) for k in uses):
                continue
            if any(re.search(rf'\b{v}\b(?!, \d+\))', lines[k]) for k in uses):
                continue
            if m.group(3):
                st = f'cur_{fa.group(1)}_{off}'
                d = f'struct {st} {{ ' + (f'char pad_0[{off}]; ' if int(off) else '') + 'u32* cur; };'
                if d not in new:
                    new.append(d)
                ref = f'(({st}*){base})->cur'
            else:
                hits = [k for k, d in enumerate(new) if re.search(rf'\b(?:u32|void\*|char\*) {off};', d)]
                t = re.search(rf'(\w+)\* {base}\b', code)
                hits = [k for k in hits if t and re.match(rf'struct {t.group(1)} \{{', new[k])] or hits
                if not hits and not any(re.search(rf'u32\* {off};', d) for d in new):
                    continue
                for k in hits[:1]:
                    new[k] = re.sub(rf'\b(?:u32|void\*|char\*) {off};', f'u32* {off};', new[k])
                ref = f'{base}->{off}'
            def words(x):
                x = re.sub(rf'FIELD\((?:u32|int), {v}, (\d+)\)', lambda q: f'{v}[{int(q.group(1)) // 4}]', x)
                return re.sub(rf'FIELD\((\w+\*?), {v}, (\d+)\)', lambda q: f'*({q.group(1)}*)&{v}[{int(q.group(2)) // 4}]', x)
            last = uses[-1]
            seg = [words(lines[k]) for k in range(i, last + 1) if k != adv[0]]
            if sort:                                     # the words in order
                at = [k for k, x in enumerate(seg) if re.match(rf'{ind}(?:\*\(\w+\*?\*\)&)?{v}\[\d+\] = ', x)]
                key = lambda x: int(re.search(rf'{v}\[(\d+)\] = ', x).group(1))
                pure = all(re.match(rf'{ind}(?:v\d+ = |(?:\*\(\w+\*?\*\)&)?{v}\[)', seg[k]) for k in range(at[0], at[-1] + 1)) if at else False
                if pure:
                    mid = seg[at[0]:at[-1] + 1]
                    st_ = sorted([x for k, x in enumerate(mid, at[0]) if k in at], key=key)
                    seg = seg[:at[0]] + [x for k, x in enumerate(mid, at[0]) if k not in at] + st_ + seg[at[-1] + 1:]
            tail = [f'{ind}{ref} += {adv[1] // 4};']
            moved = [lines[adv[0]]] if adv[0] > last else []
            lines = lines[:i - 1] + [f'{ind}{v} = {ref};'] + seg + tail + [x for k, x in enumerate(lines) if k > last and k != adv[0]]
            lines = [re.sub(rf'^    (?:void\*|u32|int|char\*) {v};$', f'    u32* {v};', x) for x in lines]
            done += 1
        if done:
            out.append((new, '\n'.join(lines)))
    if out:
        d, c = out[0]                                    # each written to a function of its own cursor, too
    return out


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'command_writes',",1)
s=s.replace("    if out:\n        d, c = out[0]                                    # each written to a function of its own cursor, too\n    return out\n","    return out\n")
s=s.replace("            moved = [lines[adv[0]]] if adv[0] > last else []\n","")
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals command_writes",1); open(p,'w').write(s)
