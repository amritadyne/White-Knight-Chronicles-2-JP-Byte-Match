p='include/wkc2_vmath.h'; t=open(p).read()
t=t.replace("""
/* v op= x""","""
/* A float in all four elements as Havok makes it: through memory. */
static inline vf4 hk_splat(float x) { hk_quad q; q.f[0] = x; return vec_splat(q.v, 0); }

/* v op= x""")
open(p,'w').write(t)
p='tools/vmath.py'; t=open(p).read()
t=t.replace("'hk_elem', 'vadd_to'","'hk_elem', 'hk_splat', 'vadd_to'")
t=t.replace("""    if not slots or any(len(q) != 1 for q in slots.values()):
        return text
    for off,""","""    if any(len(q) != 1 for q in slots.values()):
        return text
    names = [int(x, 16) for x in re.findall(r'\\bl\\.f_([0-9a-f]+)\\.v_vec\\b', body)]
    for off in dict.fromkeys(names):                     # a float written and splatted: hk_splat (fn_00d8b168)
        w = re.findall(rf'^( +)l\\.f_{off:x}\\.v_float = (.*);\\n', body, re.M)
        r = re.findall(rf'\\bl\\.f_{off:x}\\b', body)
        if len(w) != 1 or len(r) != 2 or off in slots:
            continue
        line = f'{w[0][0]}l.f_{off:x}.v_float = {w[0][1]};\\n'
        m2 = re.search(rf'^ +(v\\d+) = l\\.f_{off:x}\\.v_vec;\\n', body, re.M)
        if m2 and len(re.findall(rf'\\b{m2.group(1)}\\b', body)) == 2 and f'vec_splat({m2.group(1)}, 0)' in body:
            body = body.replace(m2.group(0), '').replace(line, '').replace(f'vec_splat({m2.group(1)}, 0)', f'hk_splat({w[0][1]})')
            head = re.sub(rf'^ +vector float {m2.group(1)};\\n', '', head, flags=re.M)
            body = re.sub(rf'^ +vector float {m2.group(1)};\\n', '', body, flags=re.M)
        elif f'vec_splat(l.f_{off:x}.v_vec, 0)' in body:
            body = body.replace(line, '').replace(f'vec_splat(l.f_{off:x}.v_vec, 0)', f'hk_splat({w[0][1]})')
    for off,""")
t=t.replace("""CALL = re.compile""","""def reuse(text, any_operand=False):
    \"\"\"A result put in the variable of an operand that is read there for the last
    time, as the operators that change a vector in place do (fn_00d8b168).\"\"\"
    lines = text.split('\\n')
    names = {m.group(1) for x in lines if (m := re.match(r' +vector float (v\\d+);$', x))}
    k = 0
    while k < len(lines):
        m = re.match(r'( +)(v\\d+) = (.*);$', lines[k])
        if m and m.group(2) in names:
            n = m.group(2)
            where = [i for i, x in enumerate(lines) if re.search(rf'\\b{n}\\b', x)]
            sets = [i for i in where if re.match(rf' +{n} = ', lines[i])]
            olds = [v for v in dict.fromkeys(re.findall(r'\\bv\\d+\\b', m.group(3))) if v in names and v != n]
            for v in olds if any_operand else olds[:1]:
                at = [i for i, x in enumerate(lines) if re.search(rf'\\b{v}\\b', x)]
                first = min(i for i in at if not re.match(rf' +vector float {v};$', lines[i]))
                span = lines[first:max(where) + 1]
                if max(at) == k and len(sets) == 1 and not re.search(rf'&(?:{v}|{n})\\b', text) \\
                        and not any(re.match(r' *(?:for|while|do|\\}|goto|\\w+:)\\b', x) or x.strip().startswith('}') for x in lines[first:k + 1]):
                    lines = [re.sub(rf'\\b{n}\\b', v, x) for i, x in enumerate(lines) if not re.match(rf' +vector float {n};$', x)]
                    names.discard(n)
                    k -= 1
                    break
        k += 1
    return '\\n'.join(lines)


CALL = re.compile""")
t=t.replace("""            out.append((name + '+=', r))
    return out""","""            out.append((name + '+=', r))
    for name, x in list(out):
        for k, every in (('=', False), ('==', True)):
            r = reuse(x, every)
            if r != x and all(r != y for _, y in out):
                out.append((name + k, r))
    return out""")
open(p,'w').write(t)
