_PLACE = (r'(?:(?:\(\((?P<{0}c>u8|s8|char|u32|int|float)\*\)(?P<{0}b1>[\w.]+|\(&\w+(?:->|\.)f_[0-9a-f]+\))\)\[(?P<{0}i>\d+)\])|'
          r'(?P<{0}b2>a\d+|v\d+|t\d+|\(&\w+\))->f_(?P<{0}o>[0-9a-f]+)|(?P<{0}b3>l|r[0-9a-f]+_)\.f_(?P<{0}p>[0-9a-f]+)|'
          r'FIELD\(\w+\*?, (?P<{0}b4>\w+|\(&\w+\)), (?P<{0}q>\d+)\))')
_PIECE = re.compile(r'^ +' + _PLACE.format('d') + r' = \((?P<t>u8|s8|char|u32|int|float|void\*|unk_\w+\*)\)\((?:(?P<zero>0)|' + _PLACE.format('s') + r'|(?P<temp>[vt]\d+))\);$')
_PIECE_LOAD = re.compile(r'^ +(?P<v>[vt]\d+) = \((?P<t>u8|s8|char|u32|int|float|void\*|unk_\w+\*)\)\(' + _PLACE.format('s') + r'\);$')
_ALIAS = re.compile(r'^ +(v\d+) = \([\w ]+\*?\)\(\(&(\w+)(->|\.)f_([0-9a-f]+)\)\);$')


def _place(m, side, alias):
    """(address expression, offset) of a matched place."""
    g = lambda k: m.group(side + k)
    if g('b1'):
        size = 1 if g('c') in ('u8', 's8', 'char') else 4
        b, o = g('b1'), size * int(g('i'))
        n = re.fullmatch(r'\(&(\w+)(->|\.)f_([0-9a-f]+)\)', b)
        if n:
            return n[1] if n[2] == '->' else f'&{n[1]}', o + int(n[3], 16)
    elif g('b2'):
        b, o = g('b2'), int(g('o'), 16)
        b = b[1:-1] if b[0] == '(' else b
    elif g('b3'):
        b, o = '&' + g('b3'), int(g('p'), 16)
    else:
        b, o = g('b4').strip('()'), int(g('q'))
    if b in alias:
        return alias[b][0], alias[b][1] + o
    return b, o


def piece_copies(code):
    """[code]: members copied one by one, or cleared one by one, as the
    __builtin_memcpy or __builtin_memset GCC expanded by pieces (the last
    piece then comes second: fn_00595de4, 40 bytes; fn_003f5cdc, 32 bytes
    whose first is stored through another expression than the rest). Every
    run of four or more pieces that covers a block."""
    lines = code.split('\n')
    alias, out, i, changed = {}, [], 0, False
    while i < len(lines):
        dst, src, pairs, keep, size, temps, j, last, zero = None, None, {}, [], None, {}, i, i, None
        local = dict(alias)
        while j < len(lines):
            a = _ALIAS.match(lines[j])
            if a and len(re.findall(rf'(?m)^ +{a[1]} = ', code)) == 1:
                local[a[1]] = (a[2] if a[3] == '->' else f'&{a[2]}', int(a[4], 16))
                keep.append((j, lines[j]))
                j += 1
                continue
            m = _PIECE_LOAD.match(lines[j])
            if m and len(re.findall(rf'\b{m["v"]}\b', code)) == 3:                      # declared, set, stored
                temps[m['v']] = _place(m, 's', local)
                j += 1
                continue
            m = _PIECE.match(lines[j])
            if not m:
                break
            d = _place(m, 'd', local)
            s = 0 if m['zero'] else temps.pop(m['temp'], None) if m['temp'] else _place(m, 's', local)
            n = 1 if m['t'] in ('u8', 's8', 'char') else 4
            if s is None or size not in (None, n) or zero not in (None, s == 0) or dst not in (None, d[0]) or \
                    (s and src not in (None, s[0])) or d[1] in pairs:
                break
            if s and pairs and d[1] - s[1] != next(iter(pairs.items()))[0] - next(iter(pairs.items()))[1]:
                break
            size, zero, dst = n, s == 0, d[0]
            if s:
                src = s[0]
            pairs[d[1]] = s[1] if s else 0
            j += 1
            if not temps:
                last = j
        ks = sorted(pairs)
        if len(ks) >= (8 if size == 1 else 4) and last > i and ks[-1] - ks[0] == size * (len(ks) - 1) and dst != src and \
                all(_PIECE.match(l) or _PIECE_LOAD.match(l) or _ALIAS.match(l) for l in lines[i:last]):
            indent = re.match(r' *', lines[i]).group(0)
            out += [l for k, l in keep if k < last]
            at = lambda b, o: f'(char*){b} + {o}' if o else f'(char*){b}'
            if zero:
                out.append(f'{indent}__builtin_memset({at(dst, ks[0])}, 0, {size * len(ks)});')
            else:
                out.append(f'{indent}__builtin_memcpy({at(dst, ks[0])}, {at(src, pairs[ks[0]])}, {size * len(ks)});')
            alias, i, changed = local, last, True
            continue
        a = _ALIAS.match(lines[i])
        if a and len(re.findall(rf'(?m)^ +{a[1]} = ', code)) == 1:
            alias[a[1]] = (a[2] if a[3] == '->' else f'&{a[2]}', int(a[4], 16))
        out.append(lines[i])
        i += 1
    if not changed:
        return []
    new = '\n'.join(out)
    for v in re.findall(r'(?m)^    [^=;(]*?\b([vt]\d+);$', new):                          # variables no longer used
        if len(re.findall(rf'\b{v}\b', new)) == 1:
            new = re.sub(rf'(?m)^    [^=;(]*?\b{v};\n', '', new)
    outs = [new]
    void = re.sub(r'\n    return \((?:u32|int|void\*)\)\([^\n]*\.f_[0-9a-f]+\);\n\}$', '\n}', new)   # a register left over by the copy
    if void != new and 'return ' not in void:
        outs.append(re.sub(r'^\S+ (fn_)', r'void \1', void))
    return outs


