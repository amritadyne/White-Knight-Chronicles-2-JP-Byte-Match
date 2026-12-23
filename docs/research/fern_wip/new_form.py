_FIELD = re.compile(r'^ +(.+?) (f_([0-9a-f]+))((?:\[\d+\])*);$')
_SIZES = {'u8': 1, 's8': 1, 'char': 1, 'bool': 1, 'u16': 2, 's16': 2, 'short': 2, 'u32': 4, 'int': 4, 's32': 4, 'float': 4,
          'u64': 8, 's64': 8, 'double': 8, 'vec': 16, 'vf4': 16, 'vector float': 16}
_FILLED = re.compile(r'(?m)^( +)((?:fn|stub)_([0-9a-f]{8})(?:_\d+)?)\((\(void\*\)\(\(&l(?:\.f_([0-9a-f]+))?\)\))(?:, )?(.*)\);$')
HANDLE = 'struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };'


def _record_members(decl):
    """([(offset, type, size)], end) of a lifted record's declaration, or None."""
    out, end = [], 0
    for l in decl.split('\n')[1:]:
        p = re.fullmatch(r' +char pad_([0-9a-f]+)\[(\d+)\];', l)
        if p:
            end = int(p[1], 16) + int(p[2])
            continue
        f = _FIELD.match(l)
        if f:
            size = 4 if '*' in f[1] else _SIZES.get(f[1])
            if f[4] or not size:
                return None
            out.append((int(f[3], 16), f[1], size))
            end = int(f[3], 16) + size
        elif not l.startswith('}'):
            return None
    return out, end


def _handles(version, inline):
    """The 12-byte objects of a value_returns version (r<offset>_) passed on
    by value (GCC loads the second doubleword with li 0; rldimi 32,0), made
    in the argument itself when inline."""
    from lift import _call_spans, callee_name
    decls, code, calls = list(version[0]), version[1], dict(version[2])
    hit = False
    for v in sorted(set(re.findall(r'\b(r[0-9a-f]+_)\.f_0\b', code))):
        two = re.compile(r'\(u64\)\(' + v + r'\.f_0\), \(u64\)\(\(\(unsigned long long\)\(0\) & 0xffffffffULL\) \| '
                         r'\(\(\(unsigned long long\)\(' + v + r'\.f_8\) << 32\) & 0xffffffff00000000ULL\)\)')
        here = False
        while True:
            m = two.search(code)
            if not m:
                break
            taker = None
            for key, sig in calls.items():
                name = callee_name(key, sig[2])
                for b, e, args in _call_spans(code, name):
                    if b <= m.start() < e:
                        i = next((i for i, x in enumerate(args) if x.strip() == f'(u64)({v}.f_0)'), None)
                        if i is not None:
                            taker = key, i
            if not taker:
                return None
            key, i = taker
            rtype, types, local = calls[key]
            types = list(types)
            if types[i:i + 2] == ['u64', 'u64']:
                calls[key] = (rtype, types[:i] + ['bv_ret_s12'] + types[i + 2:], local)
            elif types[i:i + 1] != ['bv_ret_s12']:
                return None
            code = code[:m.start()] + v + code[m.end():]
            hit = here = True
        made = here and re.search(r'(?m)^ +(bv_\w+) ' + v + r'(?: = |;)', code)
        if made and made[1] != 'bv_ret_s12':
            decls = [d for d in decls if not d.startswith(f'struct {made[1]} ')]
            calls = {k: ('bv_ret_s12', *x[1:]) if x[0] == made[1] else x for k, x in calls.items()}
            code = re.sub(rf'\b{made[1]}\b', 'bv_ret_s12', code)
    if not hit:
        return None
    if inline:
        for m in list(re.finditer(r'(?m)^ +bv_ret_s12 (r[0-9a-f]+_) = (.*);\n', code))[::-1]:
            rest = code[m.end():]
            again = re.search(rf'(?m)^ +bv_ret_s12 {m[1]} = ', rest)
            uses = [x for x in re.finditer(rf'\b{m[1]}\b', rest) if not again or x.start() < again.start()]
            if len(uses) == 1:
                code = code[:m.start()] + rest[:uses[0].start()] + m[2] + rest[uses[0].end():]
    return [HANDLE] + [d for d in decls if d != HANDLE], code, calls


def value_returns(decls, code, calls, address):
    """[(decls, code, calls)]: objects of the frame record that a call fills
    through its first argument as structs the callee returns by value, each
    its own local made at the call (or assigned there), and one of 12 bytes
    then passed on by value (fn_00046f70; fn_0002b48c returns a memory
    pool's handle, which fn_0002b9a0 and fn_0002baf8 take). All of them, or
    one alone; permute.byval_returns does the case of a frame that holds
    nothing else."""
    from lift import callee_name
    m = re.search(r'(?m)^ +(unk_[0-9a-f]{8}_l) l;$', code)
    k = [i for i, x in enumerate(decls) if m and x.startswith(f'struct {m[1]} {{')]
    got = _record_members(decls[k[0]]) if len(k) == 1 else None
    if not got:
        return []
    members, end = got
    places = sorted({int(x[1] or '0', 16) for x in re.finditer(r'\(&l(?:\.f_([0-9a-f]+))?\)(?!->)', code)})
    names = {callee_name(key, v[2]): key for key, v in calls.items()}
    filled = list(_FILLED.finditer(code))
    made = []
    for x in filled:
        key = names.get(x[2])
        if key is not None and calls[key][0] == 'void' and list(calls[key][1][:1]) == ['void*'] and \
                len(re.findall(rf'\b{x[2]}\(', code)) == sum(y[2] == x[2] for y in filled):
            made.append((x, key, int(x[5] or '0', 16)))

    def build(chosen, at_call):
        extent = {n: min([q for q in places if q > n] + [end]) for n in chosen}
        by = {}
        for x, key, n in made:
            if n in chosen:
                by.setdefault(key, []).append(n)
        if any(n not in chosen for x, key, n in made if key in by):
            return None
        largest = {key: max(ns, key=lambda q: extent[q] - q) for key, ns in by.items()}
        kind = {}                                   # object -> the object whose size its type has
        for x, key, n in made:
            if n in chosen and kind.setdefault(n, largest[key]) != largest[key]:
                return None
        types = []
        for n in sorted(set(kind.values())):
            shape = {}
            for q, t in kind.items():
                if t == n:
                    for a, ty, size in members:
                        if q <= a < extent[q]:
                            shape.setdefault(a - q, (ty, size))
            pos, lines = 0, []
            for a in sorted(shape):
                ty, size = shape[a]
                if a < pos:
                    return None
                if a > pos:
                    lines.append(f'    char pad_{pos:x}[{a - pos}];')
                ty = 'vector float' if ty == 'vec' else re.sub(r'^(unk_\w+)', r'struct \1', ty)
                lines.append(f'    {ty} f_{a:x};')
                pos = a + size
            if extent[n] - n > pos:
                lines.append(f'    char pad_{pos:x}[{extent[n] - n - pos}];')
                pos = extent[n] - n
            if pos <= 0:
                return None
            if pos % 4:
                lines.append(f'    char pad_{pos:x}[{4 - pos % 4}];')
            types.append(f'struct bv_{address:08x}_{n:x} {{\n' + '\n'.join(lines) + '\n};')
        new, c2 = code, dict(calls)
        for x, key, n in made:
            if n in chosen:
                tag = f'bv_{address:08x}_{kind[n]:x}'
                new = new.replace(x[0], f'{x[1]}{tag + " " if at_call else ""}r{n:x}_ = {x[2]}({x[6]});', 1)
                c2[key] = (tag, list(calls[key][1][1:]), calls[key][2])

        def renamed(z):
            a = int(z[1], 16)
            return next((f'r{n:x}_.f_{a - n:x}' for n in chosen if n <= a < extent[n]), z[0])
        new = re.sub(r'(?:\(&l\)->|\bl\.)f_([0-9a-f]+)\b', renamed, new)
        if 0 in chosen:
            new = re.sub(r'\(&l\)(?!->)', '(&r0_)', new)
        for n in chosen:
            new = new.replace(f'(&r{n:x}_.f_0)', f'(&r{n:x}_)')
        line = f'    {m[1]} l;\n'
        own = '' if at_call else ''.join(f'    bv_{address:08x}_{kind[n]:x} r{n:x}_;\n' for n in sorted(chosen))
        used = re.search(r'\bl\b', new.replace(line, ''))
        return list(decls) + types, new.replace(line, (line if used else '') + own, 1), c2

    offsets = sorted({n for _, _, n in made})
    out, seen = [], set()
    for chosen in ([offsets] + ([[n] for n in offsets] if len(offsets) > 1 else []))[:6] if offsets else ():
        for at_call in (True, False):
            v = build(chosen, at_call)
            if not v:
                continue
            by_value = [w for w in ([_handles(v, i) for i in ((True, False) if at_call else (False,))]) if w]
            for w in by_value or [v]:
                if w[1] not in seen:
                    seen.add(w[1])
                    out.append(w)
    return out


