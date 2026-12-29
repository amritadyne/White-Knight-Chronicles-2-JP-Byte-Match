def twin_pointers(decls, code, calls, address):
    """[(decls, code, calls)]: in a function that forms.base_objects marked
    (a constructor with a landing pad), the object is reached through its
    parameter, through a pointer of a twin type and through `this`. To GCC
    these are different pointers, so it keeps a vtable store that a later one
    overwrites and picks other registers (fn_00647664: the first store through
    the parameter, the rest through the twin, the last call with `this`)."""
    if not re.search(r'^    //base[to]? ', code, re.M):
        return []
    head = code.split('\n', 1)[0]
    m = re.search(r'\((unk_[0-9a-f]{8}_a0)\* (\w+)', head)
    if not m or not any(d.startswith(f'struct {m.group(1)} {{') for d in decls):
        return []
    tag, a0 = m.groups()
    body = code[len(head):]
    use = re.compile(rf'\b{tag}_tp\({a0}\)|\b{a0}\b|(?<=\(void\*\)\()this(?=\))')
    uses = [x for x in use.finditer(body) if not body[body.rfind('\n', 0, x.start()) + 1:].startswith('    //')]
    if not uses or len(uses) > 80:
        return []
    twin = f'{tag}_tp({a0})'
    kinds = ['a' if x.group(0) == a0 else 't' if x.group(0) == twin else 'h' for x in uses]
    whole = [bool(re.match(r'\)+[,)]', body[x.end():])) and body[:x.start()].endswith('(void*)(') for x in uses]
    n, new = len(uses), []

    def add(ks):
        ks = [k if k != 'h' or w else 't' for k, w in zip(ks, whole)]
        if ks != kinds and ks not in new:
            new.append(ks)
    if f'{tag}_tp' not in '\n'.join(decls):
        for first in range(1, min(n, 4)):
            for x, y in ('at', 'ta'):
                add([x] * first + [y] * (n - first))
                add([x] * first + ['h' if w else y for w in whole[first:]])
                add([x] * first + [y] + [x] * (n - first - 1))
                add([x] * first + [y] + ['h' if w else x for w in whole[first + 1:]])
        add(['h' if w else 'a' for w in whole])
        at = max(i for i, d in enumerate(decls) if d.startswith(f'struct {tag} {{'))
        decls = decls[:at + 1] + [decls[at].replace(tag, tag + '_t', 1),
                                  f'static inline {tag}_t* {tag}_tp({tag}* p) {{ return ({tag}_t*)p; }}'] + decls[at + 1:]
    else:
        for i in range(n):
            for k in 'ath':
                if k != 'h' or whole[i]:
                    add(kinds[:i] + [k] + kinds[i + 1:])
    out = []
    for ks in new:
        text, at = '', 0
        for x, k in zip(uses, ks):
            text += body[at:x.start()] + {'a': a0, 't': twin, 'h': 'this'}[k]
            at = x.end()
        out.append((decls, head + text + body[at:], calls))
    return out
