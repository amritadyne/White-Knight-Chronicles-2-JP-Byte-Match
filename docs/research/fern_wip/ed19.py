p='tools/forms.py'; s=open(p).read()
new=r'''def walk_indexes(decls, code):
    """[(decls, code)]: `p = X; for (i = 0; ..; i++) { .. FIELD(T, p, o) ..;
    p += K; }`, the pointer GCC makes of an index, as X[i].f: X read in
    place, or kept in a typed local, or the element in one (fn_0028121c,
    fn_00587a88)."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    lines = code.split('\n')
    out = []
    for h in range(1, len(lines) - 1):
        m = re.fullmatch(r'( +)for \((v\d+) = 0; .*; \2\+\+\) \{', lines[h])
        if not m or not fa:
            continue
        pad, ix = m.groups()
        e = next((k for k in range(h + 1, len(lines)) if lines[k] == pad + '}'), None)
        if e is None:
            continue
        steps, k = {}, e - 1
        while k > h and (q := re.fullmatch(rf'{pad}    (v\d+) = \((?:void\*|u32|int|char\*)\)\(\(char\*\)(v\d+) \+ (\d+)\);', lines[k])):
            steps[q.group(1)] = (q.group(2), int(q.group(3)))
            k -= 1
        last = k + 1
        init, g = {}, h
        while g > 0 and (q := re.fullmatch(rf'{pad}(v\d+) = \((?:void\*|u32|int|char\*)\)\((.*)\);', lines[g - 1])):
            init[q.group(1)] = q.group(2)
            g -= 1
        walks = [v for v, (w, n) in steps.items() if v in init and init.get(w) == init[v] and steps.get(w, (0, 0))[1] == n]
        if not walks:
            continue
        for whole in ([walks] + ([[w] for w in walks] if len({init[v] for v in walks}) > 1 else [])):
            if any(steps[v][0] not in whole for v in whole):
                continue
            body, d2, ok = '\n'.join(lines[h + 1:last]), list(decls), True
            rest = '\n'.join(lines[last:e] + lines[e + 1:])
            if any(re.search(rf'\b{v}\b', '\n'.join(y for y in rest.split('\n') if not re.match(rf'{pad}    {v} = ', y))) and steps[v][0] == v for v in whole):
                continue
            made = {}
            for v in whole:
                size, x = steps[v][1], init[v]
                if q := re.fullmatch(r'\(char\*\)\(&(.*)->f_([0-9a-f]+)\) \+ -(\d+)', x):
                    if int(q.group(2), 16) == int(q.group(3)):
                        x = q.group(1)
                mem = {}
                for q in re.finditer(rf'FIELD\(([\w ]+\*?), (?:\(char\*\))?{v}, (\d+)\)', body):
                    if mem.setdefault(int(q.group(2)), q.group(1)) != q.group(1):
                        ok = False
                if any(t not in _REC_SIZE or o + _REC_SIZE[t] > size for o, t in mem.items()):
                    ok = False
                if not ok:
                    break
                if list(mem) == [0] and _REC_SIZE[mem[0]] == size and not re.search(rf'\b{v}\b', re.sub(rf'FIELD\([\w ]+\*?, {v}, 0\)', '', body)):
                    made[v] = (mem[0], x, None)
                    continue
                pos, f = 0, []
                for o in sorted(mem):
                    if o < pos:
                        ok = False
                        break
                    f += ([f'char p{pos}[{o - pos}];'] if o > pos else []) + [f'{mem[o]} f_{o:x};']
                    pos = o + _REC_SIZE[mem[o]]
                f += [f'char p{pos}[{size - pos}];'] if pos < size else []
                tag = f'wrec_{fa.group(1)}_{v}'
                d2.insert(0, f'struct {tag} {{ {" ".join(f)} }};')
                made[v] = (tag, x, mem)
            if not ok or not made:
                continue
            for way in ('place', 'base', 'element'):
                b, pre, top = body, [], []
                for v, (t, x, mem) in made.items():
                    if way == 'place':
                        cell = f'(({t}*)({x}))[{ix}]'
                    elif way == 'base':
                        pre.append(f'{pad}{t}* b{v} = ({t}*)({x});')
                        cell = f'b{v}[{ix}]'
                    else:
                        if not re.search(rf'\b{v}\b', body):
                            continue
                        top.append(f'{pad}    {t}* e{v} = &(({t}*)({x}))[{ix}];')
                        cell = f'(*e{v})'
                    b = re.sub(rf'FIELD\(([\w ]+\*?), (?:\(char\*\))?{v}, (\d+)\)',
                               lambda q: cell + (f'.f_{int(q.group(2)):x}' if mem is not None else ''), b)
                    b = re.sub(rf'\b{v}\b', lambda _: f'(&{cell})', b)
                keep = [y for y in lines[g:h] if not any(re.match(rf'{pad}{v} = ', y) for v in made)]
                tail = [y for y in lines[last:e] if not any(re.match(rf'{pad}    {v} = ', y) for v in made)]
                y = '\n'.join(lines[:g] + keep + pre + [lines[h]] + top + [b] + tail + lines[e:])
                y = '\n'.join(q for q in y.split('\n') if not any(re.fullmatch(rf' +[\w*]+ {v};', q) and not re.search(rf'\b{v}\b', y.replace(q, '')) for v in made))
                out.append((d2, y))
    return out[:18]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'walk_indexes',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals walk_indexes",1); open(p,'w').write(s)
