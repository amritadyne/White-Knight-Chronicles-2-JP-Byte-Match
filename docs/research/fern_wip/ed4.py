p='tools/forms.py'; s=open(p).read()
new=r'''def case_switches(code):
    """[code]: `if (x) return; A; return;`, or `if (x == 0) { A }` at the end,
    as `switch (x) { case 0: A; break; }`: GCC lays case 0 out last and gives
    each way its own epilogue (fn_0004f430)."""
    lines = code.split('\n')
    out = []
    for i, x in enumerate(lines):
        m = re.fullmatch(r'( +)if \(\(int\)\((.*)\) (!=|==) \(int\)\((-?\d+)\)\) \{', x)
        if not m or not _balanced(m.group(2)):
            continue
        ind = m.group(1)
        e = next((k for k in range(i + 1, len(lines)) if lines[k] in (ind + '}', ind + '} else {')), None)
        if e is None:
            continue
        head = f'{ind}switch ((int)({m.group(2)})) {{\n{ind}case {m.group(4)}:'
        if m.group(3) == '!=' and lines[e] == ind + '}' and re.fullmatch(r' +return\b.*;', lines[e - 1]):
            end = next((k for k in range(e + 1, len(lines)) if not lines[k].startswith(ind)), len(lines))
            rest = lines[e + 1:end]
            if not rest:
                continue
            for d in ([f'{ind}default:'] + lines[i + 1:e], [] if lines[e - 1].strip() == 'return;' and e == i + 2 else None):
                if d is not None:
                    out.append('\n'.join(lines[:i] + [head] + rest + ([] if 'return' in rest[-1] else [f'{ind}    break;']) + d + [ind + '}'] + lines[end:]))
        elif m.group(3) == '==' and lines[e] == ind + '}':
            body = lines[i + 1:e]
            out.append('\n'.join(lines[:i] + [head] + body + ([] if re.match(r' +return\b', body[-1]) else [f'{ind}    break;']) + [ind + '}'] + lines[e + 1:]))
    return list(dict.fromkeys(out))[:12]


def member_pointers(code):
    """[code]: the addresses of members of a global that the function takes,
    held in pointers from the start (fn_00410714: addi before the load, not
    an offset in it). All, those read or written through, each alone."""
    head, _, body = code.partition('\n')
    exprs = list(dict.fromkeys(re.findall(r'\(&\(&g_\w+\)->f_[0-9a-f]+\)', body)))
    if not exprs:
        return []
    lines = body.split('\n')
    decl = next((i for i, x in enumerate(lines) if not re.match(r'^    [\w ]+\*? \w+(?:\[\d+\])?(?: __attribute__.*)?;$', x)), 0)
    n = max([int(y) for y in re.findall(r'\bv(\d+)\b', code)] or [0]) + 1
    out = []
    for g in dict.fromkeys((tuple(exprs), tuple(x for x in exprs if re.search(rf'FIELD\([\w ]+\*?, {re.escape(x)}, ', body)), *((x,) for x in exprs))):
        if not g or len(g) > 8:
            continue
        for t in ('void*', 'u8*'):
            y = '\n'.join(lines[decl:])
            d, a = [], []
            for k, x in enumerate(g):
                y = y.replace(x, f'v{n + k}')
                d.append(f'    {t} v{n + k};')
                a.append(f'    v{n + k} = ({t}){x};')
            out.append('\n'.join([head] + lines[:decl] + d + a + [y]))
    return list(dict.fromkeys(out))[:14]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'case_switches', 'member_pointers',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals case_switches member_pointers",1); open(p,'w').write(s)
