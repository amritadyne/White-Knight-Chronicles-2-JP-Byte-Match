import re
p='tools/forms.py'; s=open(p).read()
a=s.index("def far_members("); b=s.index("def aligned_locals(code):"); f=s[a:b]
f=f.replace("def far_members(decls, code):","def far_members(decls, code, calls):")
f=f.replace("    y = re.sub(rf'FIELD\\(","    flat = rf'\\(char\\*\\)\\(+{base} \\+ ({_FAR})\\)+ \\+ (-?\\d+)(?=[,)])'\n    y = re.sub(flat, lambda m: f'(char*)({m.group(1) or m.group(2) or m.group(3)}) + {int(m.group(4)) + int(m.group(5))}', code)\n    y = re.sub(r'FIELD\\((\\w+\\*?), \\(char\\*\\)\\((\\w+)\\) \\+ (\\d+), (-?\\d+)\\)',\n               lambda m: f'FIELD({m.group(1)}, {m.group(2)}, {int(m.group(3)) + int(m.group(4))})', y)\n    y = re.sub(rf'FIELD\\(",1)
i=f.index("{int(m.group(5)) + int(m.group(6))})', code)"); f=f.replace("{int(m.group(5)) + int(m.group(6))})', code)","{int(m.group(5)) + int(m.group(6))})', y)",1)
j=f.index("    y = re.sub(rf'\\(char\\*\\)\\(+{base}"); k=f.index("    y = re.sub(rf'\\(int\\)"); f=f[:j]+f[k:]
f=f.replace('''    if typed != head:
        out.insert(0, (decls, typed + '\\n' + body))
''','''    more = dict(calls)
    if typed != head:
        out.insert(0, (decls, typed + '\\n' + body))
        z = body                                   # and a0 handed on as the pointer it is
        for key, v in calls.items():
            name = callee_name(key, v[2])
            for m in list(re.finditer(rf'\\b{name}\\(', z))[::-1]:
                end = _close(z, m.end() - 1)
                args = _split_args(z[m.end():end - 1])
                for n, x in enumerate(args):
                    if re.fullmatch(r'(?:\\(int\\)|\\(u32\\))?\\(?a0\\)?', x) and n < len(v[1]):
                        args[n] = '(void*)(a0)'
                        t = list(more[key][1])
                        t[n] = 'void*'
                        more[key] = (more[key][0], t, *more[key][2:])
                z = z[:m.end()] + ', '.join(args) + z[end - 1:]
        if z != body:
            out.insert(0, (decls, typed + '\\n' + z))
''',1).replace("    return out[:12]\n","    return [(d, c, more if '(void*)(a0)' in c else calls) for d, c in out[:14]]\n")
s=s[:a]+f+s[b:]
if 'def _split_args' not in s:
    s=s.replace("_FAR = r'",'''def _split_args(text):
    args, depth, cur = [], 0, ''
    for ch in text:
        depth += (ch in '([') - (ch in ')]')
        if ch == ',' and depth == 0:
            args.append(cur.strip())
            cur = ''
        else:
            cur += ch
    return args + [cur.strip()] if cur.strip() else args


_FAR = r\'''',1)
open(p,'w').write(s)
