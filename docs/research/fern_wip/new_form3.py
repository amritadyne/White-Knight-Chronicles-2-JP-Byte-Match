_STEP = re.compile(r'\(void\*\)\((?:a0|\(&a0->f_[0-9a-f]+\)|(?:\(char\*\)\()*(?:\(&a0->f_[0-9a-f]+\)|a0)(?: \+ \d+\)?)+)\)')


def argument_cursors(decls, code):
    """[(decls, code)]: addresses of consecutive records of the first
    parameter (a script command's values) passed to calls one after another
    as the parameter stepped at each use, `f(a0++); g(a0++);`: GCC then adds
    to one register instead of computing each address from the first
    (fn_004f11a4)."""
    head, rest = code.split('\n', 1)
    if not re.search(r'\(unk_\w+_a0\* a0\b', head):
        return []
    sites = []
    for m in _STEP.finditer(rest):
        t = m.group(0)
        if t.count('(') != t.count(')'):
            continue
        f = re.search(r'f_([0-9a-f]+)', t)
        sites.append((m.start(), m.end(), (int(f[1], 16) if f else 0) + sum(int(x) for x in re.findall(r' \+ (\d+)', t))))
    left = rest
    for b, e, _ in reversed(sites):
        left = left[:b] + left[e:]
    offs = [o for _, _, o in sites]
    if len(sites) < 3 or re.search(r'\ba0\b', left) or offs != sorted(offs) or offs[-1] == 0:
        return []
    steps = {b - a for a, b in zip(offs, offs[1:])} - {0}
    size = min(steps) if steps else 0
    if size < 4 or any(o % size for o in offs):
        return []
    out = []
    for last in (False, True):
        new = rest
        for i in range(len(sites) - 1, -1, -1):
            b, e, o = sites[i]
            k = (offs[i + 1] - o) // size if i + 1 < len(sites) else int(last)
            step = '(void*)(a0)' if k == 0 else '(void*)(a0++)' if k == 1 else None
            if step is None:                               # some values skipped: after this statement
                at = new.index('\n', e)
                new = new[:at] + f'\n    a0 += {k};' + new[at:]
                step = '(void*)(a0)'
            new = new[:b] + step + new[e:]
        if offs[0]:
            new = f'    a0 += {offs[0] // size};\n' + new
        tag = f'cur{size}'
        h = re.sub(r'\(unk_\w+_a0\* a0\b', f'({tag}* a0', head)
        d = f'struct {tag} {{ u32 w[{size // 4}]; }};'
        out.append(([d] + [x for x in decls if x != d], h + '\n' + new))
    return out[:2 if offs[-1] else 1]


