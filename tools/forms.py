"""Source forms for tools/beam.py (and tools/permute.py's WKC2_PERM_ONLY):
each takes the lifted (decls, code[, calls[, address]]) and returns
[(decls, code[, calls])], or [code], one step away. FORMS lists them."""
import itertools
import re
import struct

from permute import _close, _top_split

FORMS = ['addr_arrays', 'value_returns', 'piece_copies', 'argument_cursors', 'typed_vars', 'dead_args', 'common_temps', 'swap_adds', 'narrow_params', 'swap_compares',
         'default_assigns', 'split_ifs', 'typed_globals', 'merge_branches', 'ternaries', 'long_returns', 'null_returns', 'pointer_results', 'null_pointers', 'predicate_tests', 'pure_facts', 'shared_tails', 'forgotten_returns', 'guarded_fors', 'rotated_whiles', 'peeled_lists', 'typed_returns', 'list_nodes', 'equalities', 'truth_nots', 'local_shifts', 'aligned_locals', 'single_copies', 'outer_fors', 'loop_conditions', 'case_values', 'case_splits', 'case_results', 'case_orders', 'switch_guards', 'count_params', 'walk_indexes', 'enum_states', 'bool_reads', 'far_members', 'record_bases', 'virtual_args', 'sc_clobbers', 'post_increments', 'case_switches', 'member_pointers', 'narrow_results', 'command_writes', 'wide_sums', 'param_kinds', 'struct_params', 'struct_args', 'drop_args', 'volatile_counts', 'block_copies', 'fewer_pointer_args', 'typed_cells', 'row_copies', 'tight_locals', 'one_moves', 'unread_args', 'state_returns', 'walked_fields', 'skewed_records', 'shared_addresses', 'peeled_searches', 'stepped_records', 'record_params', 'products', 'swap_returns', 'word_params', 'shared_latches', 'one_class', 'range_tests', 'split_unions', 'zero_args', 'guard_reads', 'inplace_ifs', 'short_returns', 'param_tables', 'pointer_members',
         'far_moves', 'merged_arrays', 'pointer_records', 'char_globals', 'sorted_floats',
         'file_arrays', 'signed_members', 'direct_copies', 'const_members', 'all_orders', 'volatile_counts',
         'same_structs', 'member_types',
         'lead_args', 'sub_temps', 'u32_modulos', 'copy_structs', 'rerolled_arrays', 'guard_loops', 'local_tables', 'record_walks', 'early_temps', 'gcm_reserve', 'vec_swaps', 'vec_zero', 'vec_steps', 'loop_members', 'cursor_types', 'whole_structs', 'sum_orders', 'operand_orders', 'compounds', 'signed_wides', 'byte_casts', 'wide_results', 'narrow_copies', 'pointer_nulls', 'fall_offs', 'joint_results', 'clamped_calls', 'cleanup_objects', 'new_objects', 'pad_guards', 'base_objects', 'member_objects', 'virtual_dtors', 'member_dtors', 'pad_layers', 'member_ctors', 'vptr_stores', 'handle_objects', 'tagged_values']

_AA_TOK = re.compile(r'\s*(0x[0-9a-fA-F]+|\d+\.\d*(?:e[-+]?\d+)?f?|\d+|[A-Za-z_]\w*|->|<<|>>|<=|>=|==|!=|&&|\|\||\+\+|--|.)', re.S)
_AA_BIN = {'*': 10, '/': 10, '%': 10, '+': 9, '-': 9, '<<': 8, '>>': 8, '<': 7, '>': 7, '<=': 7, '>=': 7, '==': 6, '!=': 6,
           '&': 5, '^': 4, '|': 3, '&&': 2, '||': 1}
_AA_TYPE = {'int', 'u8', 'u16', 'u32', 'u64', 's8', 's16', 's32', 's64', 'void', 'char', 'signed', 'unsigned', 'long', 'short',
            'float', 'double', 'vec', 'bool'}
_AA_SIZE = {'u8': 1, 's8': 1, 'u16': 2, 's16': 2, 'u32': 4, 's32': 4, 'int': 4, 'float': 4, 'void*': 4, 'char*': 4, 'u64': 8,
            's64': 8, 'double': 8, 'vec': 16, 'long long': 8, 'signed char': 1, 'short': 2, 'unsigned long long': 8, 'bool': 1}


def _aa_parse(text):
    """The syntax tree of a lifted expression, or None: nodes are (kind,
    start, end, ...) with offsets into text; kinds bin, cast, un, leaf."""
    toks, pos = [], 0
    while pos < len(text):
        m = _AA_TOK.match(text, pos)
        if not m:
            break
        toks.append((m.group(1), m.start(1), m.end(1)))
        pos = m.end()
    toks.append(('', len(text), len(text)))
    p = [0]

    def close(i):
        depth = 0
        while i < len(toks) - 1:
            if toks[i][0] in '([' and toks[i][0]:
                depth += 1
            elif toks[i][0] in ')]' and toks[i][0]:
                depth -= 1
                if depth == 0:
                    return i
            i += 1
        raise ValueError

    def primary():
        t, s, e = toks[p[0]]
        if t in ('-', '~', '!', '&', '*'):
            p[0] += 1
            x = primary()
            return ('un', s, x[2], t, x)
        if t == '(':
            j = close(p[0])
            inner = [x[0] for x in toks[p[0] + 1:j]]
            after = toks[j + 1][0]
            words = [x for x in inner if x != '*']
            if inner and all(re.fullmatch(r'[A-Za-z_]\w*', x) for x in words) and words \
                    and (words[0] in _AA_TYPE or inner[-1] == '*') and (after == '(' or re.match(r'\w|-$|~|&$|\*$', after)):
                p[0] = j + 1
                x = primary()
                return ('cast', s, x[2], text[toks[p[0] - 1][1]:0] or ' '.join(words) + '*' * inner.count('*'), x)
            p[0] += 1
            x = binary(0)
            if p[0] != j:
                raise ValueError
            p[0] += 1
            node = ('par', s, toks[j][2], x)
        elif re.match(r'[\w.]', t):
            p[0] += 1
            node = ('leaf', s, e)
        else:
            raise ValueError
        while toks[p[0]][0] in ('->', '.', '(', '['):
            if toks[p[0]][0] in ('->', '.'):
                p[0] += 2
            else:
                p[0] = close(p[0]) + 1
            node = ('leaf', s, toks[p[0] - 1][2])
        return node

    def binary(least):
        left = primary()
        while _AA_BIN.get(toks[p[0]][0], -1) > least:
            op = toks[p[0]][0]
            p[0] += 1
            right = binary(_AA_BIN[op])
            left = ('bin', left[1], right[2], op, left, right)
        return left
    try:
        node = binary(0)
    except (ValueError, IndexError):
        return None
    return node if toks[p[0]][0] == '' else None


def _aa_strip(n):
    while n[0] == 'par' or n[0] == 'cast' and n[3] in ('int', 'u32', 'unsigned long long', 'long long'):
        n = n[-1]
    return n


def _aa_int(text, n):
    n = _aa_strip(n)
    if n[0] == 'un' and n[3] == '-':
        v = _aa_int(text, n[4])
        return None if v is None else -v
    t = text[n[1]:n[2]]
    return int(t, 0) if n[0] == 'leaf' and re.fullmatch(r'0x[0-9a-fA-F]+|\d+', t) else None


def _aa_linear(text, n, k=1):
    """(constant, [(scale, index text)]) of an integer expression, modulo 2**32."""
    # a 64-bit shift of the index: it is unsigned (zero-extended already)
    wide = 'unsigned long long' in text[n[1]:n[2]]
    n = _aa_strip(n)
    v = _aa_int(text, n)
    if v is not None:
        return v * k, []
    if n[0] == 'bin':
        op, a, b = n[3], n[4], n[5]
        if op in '+-':
            c1, t1 = _aa_linear(text, a, k)
            c2, t2 = _aa_linear(text, b, k if op == '+' else -k)
            return c1 + c2, t1 + t2
        v = _aa_int(text, b)
        if op == '*' and v is not None and v > 0:
            return _aa_linear(text, a, k * v)
        if op == '<<' and v is not None:
            c, t = _aa_linear(text, a, k << v)
            if wide and 'unsigned long long' in text[a[1]:a[2]]:
                t = [(x, re.sub(r'^\(int\)', '(u32)', y)) for x, y in t]
            return c, t
        if op == '&' and v is not None:
            i = _aa_strip(a)
            if i[0] == 'bin' and i[3] == '<<':
                s = _aa_int(text, i[5])
                m = {0xff: 'u8', 0xffff: 'u16'}.get((v & 0xffffffff) >> s) if s is not None else None
                x = _aa_strip(i[4]) if m else None
                if m and (v & ((1 << s) - 1)) == 0:
                    return 0, [(k << s, f'({m})({text[x[1]:x[2]]})')]
            m = {0xff: 'u8', 0xffff: 'u16'}.get(v)
            if m:
                return 0, [(k, f'({m})({text[i[1]:i[2]]})')]
    return 0, [(k, f'(int)({text[n[1]:n[2]]})')]


def _aa_merge(terms):
    """Terms of the same index added: i * 4 + i * 32 is i * 36."""
    out = {}
    for k, t in terms:
        out[t] = out.get(t, 0) + k
    return [(k, t) for t, k in out.items() if k]


def _aa_nodes(code):
    """[(start, end, type or None, base text, linear index, K2)]: the FIELD
    accesses of code whose address is a base plus a scaled index, and the
    addresses (char*)B + (int)(E) standing alone (type None)."""
    out = []
    for m in re.finditer(r'\bFIELD\(', code):
        try:
            j = _close(code, m.end() - 1)
        except Exception:
            continue
        if not j:
            continue
        args = _top_split(code[m.end():j - 1])
        if len(args) != 3 or not args[2].strip().isdigit():
            continue
        r = _aa_addr(args[1])
        if r:
            out.append((m.start(), j, args[0].strip(), r[0], r[1], r[2], int(args[2])))
    spans = [(a, b) for a, b, *_ in out]
    for m in re.finditer(r'\((?:void|char)\*\)\((?=\(*\(char\*\)|\(*\(int\)\()', code):
        j = _close(code, m.end() - 1)
        if not j or any(a <= m.start() < b for a, b in spans):
            continue
        r = _aa_addr(code[m.end():j - 1])
        if r and not re.search(r'\bFIELD\(', code[m.end():j - 1]):
            out.append((m.start(), j, None, r[0], r[1], r[2], 0))
    return out


def _aa_addr(text):
    """(base text, constant, terms) of base + scaled index, or None."""
    n = _aa_parse(text)
    if n is None:
        return None
    while n[0] == 'par' or n[0] == 'cast' and n[3] in ('int', 'u32', 'void*', 'char*'):
        n = n[-1]
    if n[0] != 'bin' or n[3] != '+':
        return None
    a, b = n[4], n[5]
    for base, off in ((a, b), (b, a)):
        x = base
        while x[0] == 'par' or x[0] == 'cast' and x[3] in ('int', 'u32', 'void*', 'char*'):
            x = x[-1]
        if x[0] != 'leaf' and not (x[0] == 'un' and x[3] == '&') or _aa_int(text, x) is not None:
            continue
        c, terms = _aa_linear(text, off)
        terms = _aa_merge(terms)
        if terms and all(k > 0 for k, _ in terms):
            if len(terms) == 1 and terms[0][0] == 1 and base is a and _aa_strip(b)[0] == 'leaf' and c == 0 and False:
                continue
            return text[x[1]:x[2]], c, terms
    # (scaled index + base) + constant: the one unscaled name is the base
    # (fn_0038f5d8).
    c, terms = _aa_linear(text, n)
    names = [t for k, t in terms if k == 1 and re.fullmatch(r'\(*(?:\(int\)|\(u32\))?\(?a\d+\)*', t.strip())]
    rest = _aa_merge([(k, t) for k, t in terms if not (k == 1 and t in names[:1])])
    if len(names) == 1 and rest and all(k > 1 for k, _ in rest):
        return re.search(r'a\d+', names[0]).group(0), c, rest
    return None


def _aa_start(items, stride, least):
    """The start of a record array holding every access (K1, K2, size), with
    GCC's split of each: the 16-byte part of the array's and the member's
    offsets in the index, the rest in the displacement."""
    low = min(k1 + k2 for k1, k2, _ in items)
    high = max(k1 + k2 + s for k1, k2, s in items)
    best = None
    for s in range(low, max(-1, high - stride - 1), -1):
        if s % least:
            continue
        if best is None:
            best = s
        if all((s & ~15) + ((k1 + k2 - s) & ~15) == k1 for k1, k2, z in items if z):
            return s
    return best


def addr_arrays(decls, code):
    """_addr_arrays, and the same with element addresses held in void*
    temporaries written into the accesses first (fn_0056ff9c)."""
    from permute import _inline_ptr_temps
    out = _addr_arrays(decls, code)
    try:
        flat = _inline_ptr_temps(code)
    except Exception:
        flat = code
    if flat != code:
        out = out[:2] + _addr_arrays(decls, flat) + out[2:]
    # an array whose offset is not a multiple of its element's size holds halfwords (fn_003992dc)
    odd = re.compile(r'^(struct aa_\w+ \{ char p0\[(\d+)\]; )(u32|float|u64) x\[')
    fix = lambda d: (lambda m: m and int(m.group(2)) % 4 and f'{m.group(1)}struct {{ u16 h[{4 if m.group(3) == "u64" else 2}]; }} x[' + d[m.end():])(odd.match(d)) or d
    out = [(list(map(fix, d)), c) for d, c in out]
    return out


def skewed_records(decls, code):
    """[(decls, code)]: a record of an array read through struct aa_.. starting
    4 to 12 bytes earlier or later, so that its member sits elsewhere in it: the
    index takes the 16-byte part of each offset and the displacement the rests
    (fn_0073f2ac: 632712 + 8, not 632716 + 4)."""
    pat = re.compile(r'^(struct aa_\w+ \{ )(?:char p0\[(\d+)\]; )?(struct \{ )(?:char q0\[(\d+)\]; )?((?:(?!char)\w+ \w+; )+)(?:char (\w+)\[(\d+)\]; )?(\} x\[.*)$')
    out = []
    for i, d in enumerate(decls):
        q = pat.match(d)
        if not q:
            continue
        k, at, rest = int(q.group(2) or 0), int(q.group(4) or 0), int(q.group(7) or 0)
        odd = re.search(r'\b(?:u64|double)\b', q.group(5)) and (k + at) % 8 == 0
        for new in range(0, 16, 4):
            back = new - at                      # the record starts this much earlier
            if new == at or k - back < 0 or rest - back < 0 or (odd and (new % 8 or (k - back) % 8)):
                continue
            t = q.group(1) + (f'char p0[{k - back}]; ' if k - back else '') + q.group(3) + (f'char q0[{new}]; ' if new else '') \
                + q.group(5) + (f'char {q.group(6) or "q99"}[{rest - back}]; ' if rest - back else '') + q.group(8)
            out.append((decls[:i] + [t] + decls[i + 1:], code))
    return out[:12]


def walked_fields(decls, code):
    """[(decls, code)]: `v = (R*)(a0->f)`, the start of a walk through records:
    the member f declared R* itself (alias analysis and the null test then
    see a pointer to R), and with it R's members compared with an int
    declared int (fn_0047fe94)."""
    out = []
    t0 = re.sub(r'(?m)^    (v\d+) = \(u32\)\((.*)\);\n((?:.*\n)??)    (v\d+) = \((\w+)\*\)\(\1\);$', r'\3    \4 = (\5*)(\2);', code)
    t0 = re.sub(r'(?m)^( +)(v\d+) = \(u32\)\((.*)\);\n\1(v\d+) = \((\w+)\*\)\(\2\);$', r'\1\4 = (\5*)(\3);', t0)
    for code_ in dict.fromkeys((t0, code)):
        for m in re.finditer(r'^ +(v\d+) = \((\w+)\*\)\((?:\((?:u32|int|void\*|char\*)\))?\(*((?:\(&\w+\)|\w+)(?:->\w+)*(?:->|\.)(\w+))\)*;', code_, re.M):
            v, r, f = m.group(1), m.group(2), m.group(4)
            rec = next((i for i, d in enumerate(decls) if re.match(rf'struct {r} \{{', d)), None)
            if rec is None:
                continue
            hits = [i for i, d in enumerate(decls) if i != rec and re.search(rf'\b(?:u32|int|void\*) {f};', d)]
            for i in hits:
                d = list(decls)
                d[i] = re.sub(rf'\b(?:u32|int|void\*) {f};', f'{r}* {f};', d[i], count=1)
                if i < rec:
                    d.insert(i, f'struct {r};')
                keys = set(re.findall(rf'\(int\)\({v}->(\w+)\) (?:==|!=|<|>|<=|>=) \(int\)', code_)) | set(re.findall(rf'(?:==|!=|<|>|<=|>=) \(int\)\({v}->(\w+)\)', code_))
                e = list(d)
                for k in keys:
                    e = [re.sub(rf'\bu32 {k};', f'int {k};', x) if x.startswith(f'struct {r} {{') else x for x in e]
                c2 = code_.replace(f'(void*)({m.group(3)})', f'(void*)({m.group(3)})')
                if e != d:
                    out.append((e, c2))
                out.append((d, c2))
    return out[:12]


def unread_args(decls, code, calls):
    """[(decls, code, calls)]: a call given one more argument, an address or counter
    at hand that the callee doesn't read, so that the lifter left it out
    (fn_006aae98's member object, fn_00a58f2c, fn_00965e4c's counter)."""
    from lift import callee_name
    head = code.split('\n', 1)[0]
    have = re.findall(r'(\w+(?: ?\*)?) (a\d+)(?=[,)])', head)
    ptrs = [f'(void*)({n})' for t, n in have if t.endswith('*') or t in ('u32', 'int')]
    ints = []
    out = []
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    sites = [(n, None) for n in names] + [(None, m) for m in re.finditer(r'\((\w+\*?) \(\*\)\((void|[^()]*)\)\)', code)]
    loc = re.findall(r'(?m)^    ([\w ]+?\*?) ?(v\d+);$', code)
    for t, n in loc:
        if t.strip().endswith('*'):
            ptrs.append(f'(void*)({n})')
        else:
            ints += [f'(u32)({n})', f'(int)({n})']
    tests = [f'(void*)({x})' for x in re.findall(r'if \(\(?((?:\w+->)*\w+|FIELD\([\w ]+\*?, \w+, \d+\))\)? != 0\)', code)]
    tests += [f'(void*)({x})' for x in re.findall(r'if \(\(int\)\(((?:\w+->)+\w+)\) != \(int\)\(0\)\)', code)]
    loads = [f'(u32)({v}.f_0)' for v in re.findall(r'\b(?:bv|sp)_\w+ (a\d+)(?=[,)])', head)]
    loads += [f'(u32)({x})' for x in dict.fromkeys(re.findall(r'(?<![&\w])(?:\w+->)+f_[0-9a-f]+\b(?!->)|FIELD\((?:u32|void\*), [^,()]*, -?\d+\)', code))]
    for name, m in sites:
        if name:
            if code.count(name + '(') != 1:
                continue
            old = ', '.join(calls[names[name]][1])
            at = code.index(name + '(') + len(name)
        else:
            old, at = m.group(2), None
            j = _close(code, m.start() - 1) if code[m.start() - 1] == '(' else None
            if not j or code[j:j + 1] != '(':
                continue
            at = j
        end = _close(code, at)
        if not end or '...' in old:
            continue
        args = code[at + 1:end - 1]
        if (old in ('void', '')) != (not args.strip()):
            continue
        none = not args.strip()
        before = code[:at]
        cand = [x for x in dict.fromkeys(tests[::-1] + ptrs[::-1] + ints + loads[:5]) if (re.search(r'\b(v\d+)\b', x) is None or re.search(rf'\b{re.search(r"v[0-9]+", x).group(0)} = ', before)) and x not in args]
        for x in cand[:11]:
            ty = x[1:x.index(')')]
            orders = [ty] if none else [old + ', ' + ty] + ([ty + ', ' + old] if len(cand) < 5 else [])
            for o in orders:
                new_args = x if none else (args + ', ' + x if o.startswith(old) else x + ', ' + args)
                if name:
                    k = dict(calls)
                    c = calls[names[name]]
                    k[names[name]] = (c[0], [y for y in o.split(', ') if y != 'void'], *c[2:])
                    out.append((decls, code[:at + 1] + new_args + code[end - 1:], k))
                else:
                    out.append((decls, code[:m.start(2)] + o + code[m.end(2):at + 1] + new_args + code[end - 1:], calls))
    return out[:36]


def state_returns(decls, code):
    """[(decls, code)]: a void function made to return a member it tests or
    sets last, with the member's type (fn_00527548: bool take())."""
    if not re.match(r'(?:extern "C" )?void fn_', code) or re.search(r'\breturn;(?!\n\}\s*$)', code):
        return []
    out = []
    refs = list(dict.fromkeys(re.findall(r'(?<![\w>])((?:\(&\w+\)|a\d+)(?:->\w+)+)', code)[::-1]))
    text = '\n'.join(decls)
    body = re.sub(r'\n +return;\n\}\s*$', '\n}', code.rstrip())
    for x in refs[:5]:
        f = x.split('->')[-1]
        ts = list(dict.fromkeys(re.findall(rf'\b([\w]+\*?) {f};', text)))
        ts = ts[:2] + [{'u16': 'short', 'u8': 'signed char', 'u32': 'int'}[t] for t in ts[:2] if t in ('u16', 'u8', 'u32')]
        for t in ts:
            out.append((decls, re.sub(r'\bvoid (?=fn_)', f'{t} ', body, count=1)[:-1] + f'    return {x};\n}}'))
    return out[:10]


def one_moves(code):
    """[code]: one assignment moved elsewhere in its run of assignments, past
    nothing that sets or reads what it uses (fn_000e3f4c: the scheduler then
    lays that store out in another slot)."""
    lines = code.split('\n')
    simple = [bool(re.fullmatch(r' +(?!v\d+ = \(?\w*\)?\(?(?:fn|stub)_)[^{}]* = [^{}]*;', x)) and not re.search(r'\b(?:fn|stub)_\w+\(|\(\*\)|\+\+', x) for x in lines]
    out = []
    i = 0
    while i < len(lines):
        if not simple[i]:
            i += 1
            continue
        j = i
        while j < len(lines) and simple[j] and re.match(r' *', lines[j]).group(0) == re.match(r' *', lines[i]).group(0):
            j += 1
        run = lines[i:j]
        name = lambda x: (re.match(r' *(v\d+) = ', x) or [None, None])[1]
        clash = lambda x, y: (name(x) and re.search(rf'\b{name(x)}\b', y)) or (name(y) and re.search(rf'\b{name(y)}\b', x))
        for a in range(len(run)):
            for step in (1, -1):
                b = a
                while 0 <= b + step < len(run) and not clash(run[a], run[b + step]):
                    b += step
                    if step == -1 and b == a - 1:
                        continue                         # the same as moving the other one down
                    r = run[:a] + run[a + 1:]
                    out.append((abs(b - a), '\n'.join(lines[:i] + r[:b] + [run[a]] + r[b:] + lines[j:])))
        i = j
    out.sort(key=lambda x: x[0])
    return list(dict.fromkeys(t for _, t in out))[:90]


def fewer_pointer_args(code):
    """[code]: a call through a function pointer without its last one to
    three arguments: registers left over from the work before (fn_00a68978)."""
    out = []
    for m in re.finditer(r'\(\w+\*? \(\*\)\(([^()]+)\)\)', code):
        at = m.start() - 1
        j = _close(code, at) if code[at] == '(' else None
        if not j or code[j:j + 1] != '(' or '...' in m.group(1):
            continue
        end = _close(code, j)
        types = [x.strip() for x in m.group(1).split(',')]
        args, depth, cur = [], 0, ''
        for ch in code[j + 1:end - 1]:
            depth += (ch in '([') - (ch in ')]')
            if ch == ',' and depth == 0:
                args.append(cur.strip())
                cur = ''
            else:
                cur += ch
        args.append(cur.strip())
        if len(args) != len(types):
            continue
        for k in range(len(args) - 1, max(-1, len(args) - 4), -1):
            if re.search(r'\b(?:fn|stub)_\w+\(', ' '.join(args[k:])):
                break
            out.append(code[:m.start(1)] + (', '.join(types[:k]) or 'void') + code[m.end(1):j + 1] + ', '.join(args[:k]) + code[end - 1:])
    return out[:8]


def typed_cells(code):
    """[code]: a pointer local read only through FIELD(T, v, 0) declared T*
    and read as *v; T a u32 that is tested or returned as a pointer becomes
    void* (fn_00841910: void** t = find(..); if (t && *t) return *t;)."""
    out, both = [], code
    for m in re.finditer(r'(?m)^    (?:void\*|u32|int) ([tv]\d+);$', code):
        v = m.group(1)
        kinds = set(re.findall(rf'FIELD\(([\w ]+\*?), {v}, 0\)', code))
        if not kinds or re.search(rf'FIELD\([\w ]+\*?, {v}, [1-9-]|FIELD\([\w ]+\*?, [^,]*\b{v}\b[^,]+,', code):
            continue
        for t in ('void*', *sorted(kinds)):
            if t == 'void*' and not kinds <= {'u32', 'int', 'void*'}:
                continue
            def go(x):
                x = re.sub(rf'(?m)^    (?:void\*|u32|int) {v};$', f'    {t}* {v};', x)
                x = re.sub(rf'FIELD\([\w ]+\*?, {v}, 0\)', f'(*{v})', x)
                return re.sub(rf'(?m)^( +{v} = )(?:\((?:void\*|u32|int)\))?(.*);$', rf'\1({t}*)\2;', x)
            y = go(code)
            out += [y, re.sub(rf'(?m)^( +)return \((?:void\*|u32|int)\)\(\(\*{v}\)\);', rf'\1return (void*)(*{v});', y)]
            if t == 'void*':
                both = go(both)
    if both != code:
        out.append(both)
    return list(dict.fromkeys(out))[:16]


def row_copies(decls, code):
    """[(decls, code)]: four floats of a vector parameter stored one by one in
    a row of a member array, as one struct assignment (fn_0096d058)."""
    pat = re.compile(r'\(*\((marr_\w+)\*\)\((\w+)\)\)->arr\[(.*)\]\.v\)* = (.*)\.(f_\w+);')
    lines = code.split('\n')
    out = []
    for n in (4, 3, 2):
        for i in range(1, len(lines) - n):
            ms = [pat.search(x) for x in lines[i:i + n]]
            if not all(ms) or len({(m.group(2), m.group(3), m.group(4)) for m in ms}) != 1:
                continue
            pads = []
            for m in ms:
                q = next((re.search(r'pad\[(\d+)\]; struct \{ (float|u32|int) v; (?:char rest\[(\d+)\]; )?\} arr', d) for d in decls if d.startswith(f'struct {m.group(1)} ')), None)
                if not q:
                    break
                pads.append((int(q.group(1)), int(q.group(3) or 0) + 4))
            offs = sorted(p for p, _ in pads)
            src = ms[0].group(4)
            t = re.search(rf'(\w+) {src}[,)]', lines[0]) or re.search(rf'(?m)^    (\w+) {src};$', code)
            if len(pads) != n or offs != list(range(offs[0], offs[0] + 4 * n, 4)) or len({w for _, w in pads}) != 1 or not t:
                continue
            w = pads[0][1]
            name = ms[0].group(1) + '_row'
            rest = f' char rest[{w - 4 * n}];' if w > 4 * n else ''
            body = f'{{ char pad[{offs[0]}]; struct {{ {t.group(1)} v;{rest} }} arr[1]; }};'
            ind = re.match(r' *', lines[i]).group(0)
            stmt = f'{ind}(({name}*)({ms[0].group(2)}))->arr[{ms[0].group(3)}].v = {src};'
            out.append((list(decls) + [f'struct {name} {body}'], '\n'.join(lines[:i] + [stmt] + lines[i + n:])))
        if out:
            break
    return out


def tight_locals(code):
    """[code]: the buffer l as big as a call is told it is, or 8 and 16 bytes
    smaller (fn_00744c14)."""
    m = re.search(r'(?m)^    char l\[(\d+)\]', code)
    if not m:
        return []
    n = int(m.group(1))
    sizes = [int(x) for x in re.findall(r'\((?:u32|int)\)\((\d+)\)', code) if n - 64 <= int(x) < n and int(x) > 7]
    top = max([int(x) for x in re.findall(r'&l \+ (\d+)', code)] or [0])
    return [code[:m.start(1)] + str(k) + code[m.end(1):] for k in dict.fromkeys(sizes + [n - 8, n - 16]) if k > top]


def volatile_counts(code):
    """[code]: a count raised or lowered in memory, X = X + 1, through a
    volatile int: GCC then reads it once more after the store (fn_000c4ba4)."""
    pat = re.compile(r'(?m)^( +)(\S.*?) = (?:\((?:u32|int)\))?\((.*?) ([+-]) 1\);$')
    def go(m):
        l, r = m.group(2), re.sub(r'^\((?:u32|int)\)\((.*)\)$', r'\1', m.group(3))
        if l != r or re.fullmatch(r'[tv]\d+', l):
            return m.group(0)
        op = m.group(4) * 2
        return f'{m.group(1)}(*(volatile int*)&{l}){op};'
    y = pat.sub(go, code)
    if y == code:
        return []
    return [y, re.sub(r'(\(\*\(volatile int\*\)&.*\))(\+\+|--);', r'\2\1;', y)]


def block_copies(decls, code):
    """[(decls, code)]: words copied one by one from one object to another as
    one assignment of a struct that holds them all: GCC then moves four words
    at a time (fn_0052f50c, 40 bytes)."""
    lines = code.split('\n')
    ref = r'(?:(\w+)->f_([0-9a-f]+)|FIELD\((?:u32|int|float|void\*), (\w+), (\d+)\))'
    strip = lambda x: re.sub(r'\((?:u32|int|float|void\*)\)|[()]', '', re.sub(r'FIELD\((\w+\*?), (\w+), (\d+)\)', lambda m: f'{m.group(2)}->f_{int(m.group(3)):x}', x))
    simple = re.compile(r'^(\w+)->f_([0-9a-f]+)$')
    out = []
    i = 1
    while i < len(lines):
        temps, pairs, j = {}, {}, i
        src = dst = None
        last = i
        while j < len(lines):
            m = re.fullmatch(r' +(\S.*?) = (.*);', lines[j])
            if not m:
                break
            l, r = strip(m.group(1)), strip(m.group(2))
            if re.fullmatch(r'[tv]\d+', l) and simple.match(r):
                temps[l] = r
            elif simple.match(l):
                r = temps.get(r, r)
                a, b = simple.match(l), simple.match(r)
                if not b or (dst and (a.group(1), b.group(1)) != (dst, src)) or a.group(1) == b.group(1):
                    break
                dst, src = a.group(1), b.group(1)
                pairs[int(a.group(2), 16)] = int(b.group(2), 16)
                last = j + 1
            else:
                break
            j += 1
        if len(pairs) >= 3:
            ks = sorted(pairs)
            runs, cur = [], [ks[0]]
            for k in ks[1:]:
                if k == cur[-1] + 4 and pairs[k] == pairs[cur[-1]] + 4:
                    cur.append(k)
                else:
                    runs.append(cur)
                    cur = [k]
            runs.append(cur)
            body = lines[i:last]
            left = [t for t in temps if re.search(rf'\b{t}\b', '\n'.join(lines[last:]))]
            if all(len(r) > 1 for r in runs) and not left:
                ind = re.match(r' *', lines[i]).group(0)
                for t in ('u32', 'float'):
                    new, st = list(decls), []
                    for r in runs:
                        name = f'blk{len(r)}_{t}'
                        d = f'struct {name} {{ {t} v[{len(r)}]; }};'
                        if d not in new:
                            new.append(d)
                        at = lambda o, k: f'*({name}*)((char*){o} + {k})' if k else f'*({name}*){o}'
                        st.append(f'{ind}{at(dst, r[0])} = {at(src, pairs[r[0]])};')
                    out.append((new, '\n'.join(lines[:i] + st + lines[last:])))
        i = max(j, i + 1)
    return out[:8]


def drop_args(decls, code, calls):
    """[(decls, code, calls)]: a call without one of its arguments, not the last
    (fewer_args does those): an integer register the lift took for one while
    the callee only reads floats (fn_0006ec68). All callees of the same
    address and types become one."""
    from lift import _call_spans, callee_name
    out, every = [], (code, dict(calls))
    for key, (rtype, types, *rest) in calls.items():
        name = callee_name(key, rest[0])
        fl = [t in ('float', 'double') for t in types]
        for i in range(len(types) - 1):
            if types[i] in ('float', 'double'):
                continue
            def go(text, k):
                spans = _call_spans(text, name)
                if not spans or any(len(a) != len(types) or re.search(r'\b(?:fn|stub)_\w+\(|\+\+|--', a[i]) for _, _, a in spans):
                    return None
                new = [t for j, t in enumerate(types) if j != i]
                k = dict(k)
                k[key] = (rtype, new, *rest)
                target = key if isinstance(key, int) else key[0]
                same = next((x for x, v in k.items() if x != key and (x if isinstance(x, int) else x[0]) == target and list(v[1]) == new and v[0] == rtype), None)
                to = name
                if same is not None:
                    to = callee_name(same, k[same][2])
                    del k[key]
                for b, e, a in reversed(spans):
                    text = text[:b] + f'{to}({", ".join(x for j, x in enumerate(a) if j != i)})' + text[e:]
                return text, k
            r = go(code, calls)
            if r:
                out.append((decls, *r))
                if i == 0 and any(fl):
                    every = go(*every) or every
    if every[0] != code:
        out.insert(0, (decls, *every))
    return out[:24]


def struct_params(decls, code):
    """[(decls, code)]: a parameter that is a small struct passed by value:
    the function then stores its register in the caller's frame even when
    it doesn't use it (fn_00a3ce2c: std r3,160(r1)). Unused ones, then
    those used as one word."""
    head, _, rest = code.partition('\n')
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', head)
    out = []
    for m in re.finditer(r'\b(int|u32|void\*) (a\d+)(?=[,)])', head) if fa else []:
        ty, v = m.groups()
        used = re.search(rf'\b{v}\b', rest)
        for body in (('u32 f_0; u32 f_4;',) if not used else (f'{ty} f_0;', f'{ty} f_0; u32 f_4;')):
            name = f'sp_{fa.group(1)}_{v}'
            out.append((list(decls) + [f'struct {name} {{ {body} }};'], head[:m.start()] + f'{name} {v}' + head[m.end():] + '\n' + re.sub(rf'\b{v}\b', f'{v}.f_0', rest)))
    if len(re.findall(r'\ba\d+\b', head)) == 1 and not re.search(r'\ba0\b', rest):   # an unused object before it
        for d, c in list(out):
            for n in (1, 2, 3):
                out.append((d, re.sub(r'\((\w+) a0(?=[,)])', '(' + ''.join(f'int a{k}, ' for k in range(n)) + rf'\1 a{n}', c, count=1)))
    for i, d in enumerate(decls):                       # the lift's 4 bytes are the first of 8
        q = re.match(r'(struct bv_\w+ \{ (?:u32|int|float|void\*) f_0; )\};$', d)
        if q:
            out.append((decls[:i] + [q.group(1) + 'u32 f_4; };'] + decls[i + 1:], code))
    return out[:16]


def struct_args(decls, code, calls):
    """[(decls, code, calls)]: a local of 12 bytes handed to a call in two
    registers, the second with its low half empty, passed as the struct it is
    (fn_0080d7a0)."""
    from lift import _call_spans, callee_name
    out = []
    part = re.compile(r'^\(u64\)\(\(\(unsigned long long\)\(0\) & 0xffffffffULL\) \| \(\(\(unsigned long long\)\((l\w*)\.f_([0-9a-f]+)\) << 32\) & 0xffffffff00000000ULL\)\)$|^\(u64\)\(\(\(\(unsigned long long\)\((l\w*)\.f_([0-9a-f]+)\) << 32\) & 0xffffffff00000000ULL\) \| .*\)$|^\(u64\)\(\(unsigned long long\)\((l\w*)\.f_([0-9a-f]+)\) << 32\)$')
    for key, (rtype, types, *more) in calls.items():
        spans = _call_spans(code, callee_name(key, more[0]))
        if len(spans) != 1 or len(spans[0][2]) != len(types):
            continue
        b, e, args = spans[0]
        for i in range(len(args) - 1):
            q = part.match(args[i + 1])
            p = re.match(r'^\(u64\)\((l\w*)\.f_([0-9a-f]+)\)$', args[i])
            if not q or not p:
                continue
            l, off = next((q.group(x), q.group(x + 1)) for x in (1, 3, 5) if q.group(x))
            if l != p.group(1) or int(off, 16) != int(p.group(2), 16) + 8:
                continue
            t = re.search(rf'(?m)^    (\w+) {l}(?: __attribute__\(\(aligned\(\d+\)\)\))?;$', code)
            i_ = next((k for k, d in enumerate(decls) if t and re.match(rf'struct {t.group(1)} \{{', d)), None)
            if i_ is None or len(re.findall(rf'\b{l}\.f_', code)) != 2 or int(p.group(2), 16):
                continue
            for w in ('u32', 'float'):
                d = list(decls)
                d[i_] = f'struct {t.group(1)} {{ {w} f_0, f_4, f_8; }};'
                k = dict(calls)
                k[key] = (rtype, list(types[:i]) + [f'struct {t.group(1)}'] + list(types[i + 2:]), *more)
                new = args[:i] + [l] + args[i + 2:]
                name = code[b:code.index('(', b)]
                for n in range(len(new), max(i, len(new) - 2), -1):
                    k2 = dict(k)
                    k2[key] = (rtype, k[key][1][:n], *more)
                    out.append((d, code[:b] + f'{name}({", ".join(new[:n])})' + code[e:], k2))
                    # l is what the call before returned in memory: passed straight on
                    for key3, (r3, t3, *m3) in calls.items():
                        n3 = callee_name(key3, m3[0])
                        z = re.search(rf'(?m)^ +{n3}\((.*)\);\n(?=[^\n]*{re.escape(name)}\()', code[:e])
                        sp = _call_spans(code, n3)
                        if not z or len(sp) != 1 or key3 == key or not sp[0][2] or not re.fullmatch(rf'(?:\(void\*\)|[()&])*{l}\)*', sp[0][2][0]):
                            continue
                        k4 = dict(k2)
                        k4[key3] = (f'struct {t.group(1)}', list(t3[1:]), *m3)
                        made = f'{n3}({", ".join(sp[0][2][1:])})'
                        y = code[:z.start()] + code[z.end():b] + f'{name}({", ".join(made if x == l else x for x in new[:n])})' + code[e:]
                        y = re.sub(rf'(?m)^    \w+ {l}(?: __attribute__.*)?;\n', '', y)
                        out.append((d, re.sub(rf'(?m)^( +v\d+ = )\(int\)\(\(&{l}\)\);$', r'\1(int)(0);', y), k4))
    return out


def wide_sums(code):
    """[code]: a sum stored in 64 bits without its operands' and its own int
    casts: ld, ld, add, std (fn_002c1938)."""
    y = re.sub(r'= \(u64\)\(\(int\)\(((?:\w+->)+\w+)\) ([+-]) \(int\)\(((?:\w+->)+\w+)\)\);', r'= \1 \2 \3;', code)
    return [y] if y != code else []


def param_kinds(code):
    """[code]: one integer parameter declared with each other width and sign:
    the caller has already extended it, so the function doesn't (fn_001502d0's
    a2 is no short, fn_005a2b68's index is a u16)."""
    head, _, body = code.partition('\n')
    out = []
    for m in re.finditer(r'\b(int|u32|u16|u8|short|signed char|bool) (a\d+)(?=[,)])', head):
        for t in ('u32', 'int', 'u16', 'u8', 'short', 'void*'):
            if t == m.group(1):
                continue
            y = body
            if t == 'void*':
                y = re.sub(rf'\(void\*\)\(\(int\){m.group(2)}\)', f'{m.group(2)}', y)
            out.append(head[:m.start()] + f'{t} {m.group(2)}' + head[m.end():] + '\n' + y)
            z = re.sub(r'(?m)^    (?:int|u32) (v\d+);$', rf'    {t} \1;', y) if t in ('u16', 'u8', 'short') else y
            if z != y:
                out.append(head[:m.start()] + f'{t} {m.group(2)}' + head[m.end():] + '\n' + re.sub(r'(?m)^( +v\d+ = )\(int\)', rf'\1({t})', z))
    return out[:40]


def command_writes(decls, code):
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
            lines = lines[:i - 1] + [f'{ind}{v} = {ref};'] + seg + tail + [x for k, x in enumerate(lines) if k > last and k != adv[0]]
            lines = [re.sub(rf'^    (?:void\*|u32|int|char\*) {v};$', f'    u32* {v};', x) for x in lines]
            done += 1
        if done:
            out.append((new, '\n'.join(lines)))
    return out


def narrow_results(decls, code, calls):
    """[(decls, code, calls)]: a call whose result is only used as (u32)(t) &
    0xff declared to return a u8, held in a u8 (fn_00558b3c: narrowed once,
    for both uses); bool as well."""
    from lift import callee_name
    out = []
    for key, (rtype, types, *more) in calls.items():
        name = callee_name(key, more[0])
        for m in re.finditer(rf'(?m)^ +(t\d+) = (?:\(\w+\*?\)\()?{name}\(', code):
            t = m.group(1)
            n = len(re.findall(rf'\b{t}\b', code))
            for mask, kinds in (('0xff', ('u8', 'bool')), ('0xffff', ('u16',))):
                if n - 2 != len(re.findall(rf'\(\(u32\)\({t}\) & {mask}\)', code)) or n < 3 or code.count(name + '(') != 1:
                    continue
                for kind in kinds:
                    y = re.sub(rf'\(\(u32\)\({t}\) & {mask}\)', f'({t})', code)
                    y = re.sub(rf'(?m)^    (?:int|u32) {t};$', f'    {kind} {t};', y)
                    k = dict(calls)
                    k[key] = (kind, types, *more)
                    out.append((decls, y, k))
    return out[:12]


def case_switches(code):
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


def _sc_clobbers(code, back):
    """[code]: a system call that may change r4-r10 as well: what the function
    still needs is then kept in r31 (fn_00b37ff0)."""
    y = code
    for m in list(re.finditer(r'__asm__ volatile \("sc" : (.*?) : (.*?) : ("r0", )("r12", )', code))[::-1]:
        used = {int(x) for x in re.findall(r'sc(\d+)', m.group(1) + m.group(2))}
        extra = re.findall(r'"r"\(sc(\d+)\)', m.group(2))
        y = y[:m.start(4)] + ''.join(f'"r{r}", ' for r in range(4, 11) if r not in used) + y[m.start(4):]
        if back and extra and not re.sub(r'"r"\(sc\d+\)|[, ]', '', m.group(2)):   # each register comes back changed
            y = y[:m.start(1)] + m.group(1) + ''.join(f', "+r"(sc{r})' for r in extra) + ' : ' + y[m.end(2):]
    if y == code:
        return []
    out = [y]
    if re.search(r'(?m)^    return \(int\)\(v\d+\);\n\}\s*$', y) and y.count('return') == 1:
        out.append(re.sub(r'(?m)^    return \(int\)\(v\d+\);\n', '', re.sub(r'\bint (?=fn_)', 'void ', y, count=1)))
    return out


def sc_clobbers(code):
    out = list(dict.fromkeys(_sc_clobbers(code, True) + _sc_clobbers(code, False)))
    if re.match(r'(?:u64|void\*) fn_', code):              # the error code returned as an int (fn_00ba6124)
        out += [re.sub(r'(?m)^( +return )\((?:u64|void\*)\)', r'\1(int)', re.sub(r'^(?:u64|void\*) ', 'int ', c)) for c in out + [code]]
    return out


def post_increments(code):
    """[code]: `x + 1` stored back where the function ends with nothing to
    return, returning the value before: return x++ (fn_00131430)."""
    m = re.search(r'(?m)^    (\S.*) = \((?:u32|int|u16)\)\((v\d+) ([+-]) 1\);\n(?:    return;\n)?\}\s*$', code)
    if not m or not re.match(r'void fn_', code):
        return []
    out = []
    for t in ('u32', 'void*', 'int'):
        y = re.sub(r'\bvoid (?=fn_)', t + ' ', code[:m.start()], count=1)
        out.append(y + f'    return ({t}){m.group(1)}{m.group(3) * 2};\n}}')
        out.append(y + f'    {m.group(1)} = {m.group(2)} {m.group(3)} 1;\n    return ({t}){m.group(2)};\n}}')
        z = re.sub(rf'(?m)^( +){m.group(2)} = [^;]*;\n', '', y)
        z = re.sub(r'(?m)^    \} else \{\n(?=    \})', '', z)
        out.append(z + f'    return ({t}){m.group(1)}{m.group(3) * 2};\n}}')
    return out


def virtual_args(decls, code):
    """[(decls, code)]: a virtual call handed on the function's own parameters,
    which the lift left out because the callee is unknown: a1.. in their
    places, the last one or the one kept in l by its address
    (fn_00b13564: o->vf2(a1, a2, a3, &l))."""
    head = code.split('\n', 1)[0]
    params = re.findall(r'(\w+(?: ?\*)?) (a\d+)(?=[,)])', head)
    out = []
    for m in re.finditer(r'\(\((\w+)\*\)\(((?:[^()]|\([^()]*(?:\([^()]*\)[^()]*)*\))*)\)\)->(vf\d+)\(\)|\b(\w+)->(vf\d+)\(\)', code):
        cls, vf, at = m.group(1), m.group(3) or m.group(5), m.end() - 1
        if cls is None:
            t = re.search(rf'\b(\w+)\* {m.group(4)}\b', code)
            cls = t and t.group(1)
        i = next((i for i, d in enumerate(decls) if cls and re.match(rf'struct {cls} \{{', d) and re.search(rf'\b{vf}\((?:void)?\)', d)), None)
        if i is None or code.count(vf + '(') != 1:
            continue
        lists = []
        own = [(t.replace(' ', ''), v) for t, v in params[1:]]
        for k in range(1, len(own) + 1):
            lists.append([(t if t.endswith('*') is False or t == 'void*' else 'void*', f'({"void*" if t.endswith("*") else t})({v})') for t, v in own[:k]])
        l = re.search(r'(?m)^    \w+ (l\d*)(?:\[\d+\])?(?: __attribute__.*)?;$', code)
        if l:
            a = ('void*', f'(void*)((&{l.group(1)}))')
            more = [[*x[:-1], a] for x in lists] + [[*x, a] for x in lists] + [[a]]
            lists = more + lists
        for x in lists[:16]:
            d = list(decls)
            d[i] = re.sub(rf'\b{vf}\((?:void)?\)', f'{vf}({", ".join(t for t, _ in x)})', d[i], count=1)
            out.append((d, code[:at] + ', '.join(v for _, v in x) + code[at:]))
    return out[:30]


def record_bases(decls, code):
    """[(decls, code)]: a member at base + index * size + constant, reached as
    a record of an array that starts at the base itself, stepped to the index
    first: ((R*)a0 + a2)[21].w[0] (fn_00b45e1c)."""
    pat = re.compile(r'FIELD\((\w+\*?), \(\(int\)\(\(u32\)\((\w+)\) << (\d+)\) \+ \(int\)\((\w+)\)\) \+ (\d+), (\d+)\)')
    ms = list(pat.finditer(code))
    if not ms or not all(m.group(1) in ('u32', 'int', 'float', 'void*') and 2 <= int(m.group(3)) <= 10 for m in ms):
        return []
    recs, out = set(), []

    def sub(whole):
        def r(m):
            size = 1 << int(m.group(3))
            off = int(m.group(5)) + int(m.group(6))
            t = m.group(1).replace('*', 'p')
            recs.add(f'struct rec_{t}_{size} {{ {m.group(1)} w[{size // 4}]; }};')
            cell = f'((rec_{t}_{size}*)({m.group(4)}) + (int)({m.group(2)}))'
            if whole:
                cell = f'((rec_{t}_{size}*)({m.group(4)}))'
                return f'{cell}[(int)({m.group(2)}) + {off // size}].w[{off % size // 4}]'
            return f'{cell}[{off // size}].w[{off % size // 4}]'
        return r
    for whole in (False, True):
        y = pat.sub(sub(whole), code)
        out.append((decls + sorted(recs), y))
    return out


_FAR = r'(?:65536|131072|196608|262144|327680|393216|458752|524288|589824|655360|720896|786432|851968|917504|983040|1048576)'


def far_members(decls, code, calls):
    """[(decls, code)]: a member more than 32 KB into its object. The machine
    adds the high half apart (`addis`); the source has one offset from the
    object's pointer (fn_000fa968, fn_000f9d1c)."""
    base = r'(?:\(int\)\((\w+)\)|\(char\*\)\(?(\w+)\)?|\(?(\w+)\)?)'
    flat = rf'\(char\*\)\(+{base} \+ ({_FAR})\)+ \+ (-?\d+)(?=[,)])'
    y = re.sub(flat, lambda m: f'(char*)({m.group(1) or m.group(2) or m.group(3)}) + {int(m.group(4)) + int(m.group(5))}', code)
    y = re.sub(r'FIELD\((\w+\*?), \(char\*\)\((\w+)\) \+ (\d+), (-?\d+)\)',
               lambda m: f'FIELD({m.group(1)}, {m.group(2)}, {int(m.group(3)) + int(m.group(4))})', y)
    y = re.sub(rf'FIELD\((\w+\*?), \(?{base} \+ ({_FAR})\)?, (-?\d+)\)',
               lambda m: f'FIELD({m.group(1)}, {m.group(2) or m.group(3) or m.group(4)}, {int(m.group(5)) + int(m.group(6))})', y)
    y = re.sub(rf'\(int\)\((\w+)\) \+ ({_FAR})\b', r'(char*)(\1) + \2', y)
    if y == code:
        return []
    head, _, body = y.partition('\n')
    typed = re.sub(r'\b(?:long long|int|u32|u64|unsigned) (a0)(?=[,)])', r'char* \1', head)
    out = [(decls, y)]
    from lift import callee_name
    more = dict(calls)
    if typed != head:
        out.insert(0, (decls, typed + '\n' + body))
        z = body                                   # and a0 handed on as the pointer it is
        for key, v in calls.items():
            name = callee_name(key, v[2])
            for m in list(re.finditer(rf'\b{name}\(', z))[::-1]:
                end = _close(z, m.end() - 1)
                args = _split_args(z[m.end():end - 1])
                for n, x in enumerate(args):
                    if re.fullmatch(r'(?:\(int\)|\(u32\))?\(?a0\)?', x) and n < len(v[1]):
                        args[n] = '(void*)(a0)'
                        t = list(more[key][1])
                        t[n] = 'void*'
                        more[key] = (more[key][0], t, *more[key][2:])
                z = z[:m.end()] + ', '.join(args) + z[end - 1:]
        if z != body:
            out.insert(0, (decls, typed + '\n' + z))
    # one struct inside it, written through its own pointer
    subs = [int(x) for x in re.findall(r'FIELD\(\w+\*?, a0, (\d+)\)', y)]
    whole = [int(x) for x in re.findall(r'\(char\*\)\(a0\) \+ (\d+)', y)]
    for d, c in list(out):
        for at in list(dict.fromkeys(whole + ([min(x for x in subs if x > 32767)] if any(x > 32767 for x in subs) else []))):
            near = [x for x in subs if at <= x < at + 256]
            if len(near) < 2:
                continue
            h, _, b = c.partition('\n')
            b = re.sub(r'FIELD\((\w+\*?), a0, (\d+)\)', lambda m: f'FIELD({m.group(1)}, x0, {int(m.group(2)) - at})' if at <= int(m.group(2)) < at + 256 else m.group(0), b)
            b = b.replace(f'(char*)(a0) + {at}', 'x0')
            z = h + f'\n    char* x0 = (char*)(a0) + {at};\n' + b
            out.append((d, z))
            v = re.sub(r'(?m)^    return \(void\*\)\(+x0\)+;\n', '', re.sub(r'\bvoid\* (?=fn_)', 'void ', z, count=1))
            if v != z:
                out.append((d, v))
    return [(d, c, more if '(void*)(a0)' in c else calls) for d, c in out[:14]]


def bool_reads(decls, code):
    """[(decls, code)]: bytes the code tests (and sets to 0 or 1 at most)
    declared bool: members, FIELD(u8, ..) and ((u8*)p)[n]. A u8 may alias
    anything, so its load waits for the stores before it; a bool's does not
    (fn_0050aafc)."""
    test = r' (?:==|!=) (?:\(int\)\()?[01]\b'
    cells = {}
    for m in re.finditer(r'(?:->|\bl\.)(f_[0-9a-f]+)\b', code):
        cells.setdefault(('m', m.group(1)), []).append(m)
    for m in re.finditer(r'FIELD\(u8, [^;{}]*?, (-?\d+)\)|\(\(u8\*\)\((?:[^()]|\([^()]*\))*\)\)\[\d+\]', code):
        cells.setdefault(('c', m.group(0)), []).append(m)
    good = []
    for (k, n), ms in cells.items():
        if k == 'm' and not any(re.search(rf'\bu8 {n};', d) for d in decls):
            continue
        reads = 0
        for m in ms:
            tail = code[m.end():m.end() + 24]
            if re.match(r'\)* = \(u8\)\([01]\);', tail):
                continue
            if not re.match(rf'\)*{test}|\)* (?:&&|\|\|)|\)+ \{{', tail):
                break
            reads += 1
        else:
            if reads:
                good.append((k, n))
    if not good:
        return []
    out = []
    for fs in [good] + ([[g] for g in good][:6] if len(good) > 1 else []):
        d, c = list(decls), code
        for k, n in fs:
            if k == 'm':
                d = [re.sub(rf'\bu8 {n};', f'bool {n};', x) for x in d]
            else:
                c = c.replace(n, n.replace('FIELD(u8,', 'FIELD(bool,', 1).replace('((u8*)', '((bool*)', 1))
        out.append((d, c))
    return out


def enum_states(decls, code, calls, address):
    """[(decls, code)]: a word only ever set to constants declared an enum,
    which aliases no int: the loads around the store move past it
    (fn_00926b6c: m->state = ..)."""
    kind = f'state_{address:08x}'
    cells = {}
    for m in re.finditer(r'(?m)^ +((?:[^\n;=]*->|l\.)(f_[0-9a-f]+)|FIELD\((?:u32|int), [^\n]*?, (-?\d+)\)) = \((?:u32|int)\)\((-?\d+)\);$', code):
        cells.setdefault(('m', m.group(2)) if m.group(2) else ('c', m.group(1)), []).append(m)
    good = []
    for (k, n), ms in cells.items():
        if k == 'm':
            if not any(re.search(rf'\b(?:u32|int) {n};', d) for d in decls):
                continue
            stores = re.findall(rf'(?:->|\bl\.){n} = ([^;\n]+);', code)
            if any(not re.fullmatch(r'\((?:u32|int)\)\(-?\d+\)', x) for x in stores):
                continue
        good.append((k, n))
    out = []
    for fs in ([good] if good else []) + ([[g] for g in good][:6] if len(good) > 1 else []):
        d, c = [f'enum {kind} {{ {kind}_0, {kind}_n = 0x7fffffff }};'] + list(decls), code
        for k, n in fs:
            if k == 'm':
                d = [re.sub(rf'\b(?:u32|int) {n};', f'{kind} {n};', x) for x in d]
                c = re.sub(rf'((?:->|\bl\.){n} = )\((?:u32|int)\)', rf'\1({kind})', c)
                c = re.sub(rf'\(&\(([\w.>&()-]+)->{n}\)\)', r'(&(\1->' + n + '))', c)
            else:
                e = re.sub(r'^FIELD\((?:u32|int),', f'FIELD({kind},', n)
                c = re.sub(re.escape(n) + r' = \((?:u32|int)\)', lambda _: f'{e} = ({kind})', c)
        out.append((d, c))
    return out


def walk_indexes(decls, code):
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
            if any(re.search(rf'\b{v}\b', '\n'.join(y for y in rest.split('\n') if not any(re.match(rf'{pad}    {w} = ', y) for w in whole))) for v in whole):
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


def count_params(decls, code):
    """[code]: a `void*` parameter that is only counted with, compared or
    returned (`(char*)a2 + -1`) declared int, the result as well; and one
    used only as `a2 + K` moved on at the top, a2 += K (fn_0028121c)."""
    head, _, body = code.partition('\n')
    if any(re.search(r'\(\*\)', x) for x in (head,)):
        return []
    names = [v for v in re.findall(r'\bvoid\* (a\d+)(?=[,)])', head)
             if not re.search(rf'FIELD\([\w ]+\*?, (?:\(char\*\)\(?)?{v}\b|\b{v}->|\*\)\(?{v}\)?\)(?:->|\[)', body)]
    ret = re.match(r'void\* (?=fn_)', head) is not None
    texts = []

    def ints(h, b, ty):
        for v in names:
            h = re.sub(rf'\bvoid\* {v}\b', f'{ty} {v}', h)
            b = re.sub(rf'\(char\*\){v}\b', v, b)
            b = re.sub(rf'\(void\*\)\({v} ([+-])', rf'({ty})({v} \1', b)
        return h, b
    kinds = [(t, r) for t in ('int', 'u32') for r in ((None, 'int', 'u32') if ret else (None,))]
    if not names:
        kinds = [k for k in kinds if k[1] and k[0] == 'int']
    for ty, r in kinds:
        h, b = ints(head, body, ty) if names else (head, body)
        if r:
            h = re.sub(r'^void\* ', r + ' ', h)
            b = re.sub(r'(?m)^( +return )\((?:void\*|int|u32)\)', rf'\1({r})', b)
            b = re.sub(rf'(?m)^( +return \({r}\)\()\(char\*\)', r'\1(int)', b)
        texts.append((h, b))
    out = []
    for h, b in texts + [(head, body)]:
        if (h, b) != (head, body):
            out.append(h + '\n' + b)
        for v, ty in re.findall(r'\b(?:int|u32|void\*) (a\d+)(?=[,)])', h) and [(v, t) for t, v in re.findall(r'\b(int|u32) (a\d+)(?=[,)])', h)]:
            uses = re.findall(rf'\b{v}\b\)?(?: \+ (-?\d+))?', b)
            if len(uses) < 2 or len(set(uses)) != 1 or not uses[0]:
                continue
            c = re.sub(rf'\((?:int|u32)\)\({v}\) \+ {re.escape(uses[0])}\b|\b{v} \+ {re.escape(uses[0])}\b', v, b)
            if len(re.findall(rf'\b{v}\b', c)) == len(uses) and f'{v} + {uses[0]}' not in c:
                out.append(h + '\n' + f'    {v} += {uses[0]};\n' + c)
    return out[:24]


def switch_guards(decls, code):
    """[code]: `if ((u32)(X) > N) return; switch (X)`, the bounds check of a
    switch whose default only returns, left to GCC (fn_00212c04); its cases'
    `return;` as a break as well."""
    out = []
    for m in re.finditer(r'^( +)if \(\(u32\)\((.*)\) > \(u32\)\(\d+\)\) \{\n +return;\n\1\}\n(\1switch \()', code, re.M):
        out.append(code[:m.start()] + code[m.start(3):])
    for m in re.finditer(r'^( *)(?:\} else )?if \(\(u32\)\((.*)\) <= \(u32\)\(\d+\)\) \{\n( +switch \((?s:.*?)^\1    \}\n)\1\}\n', code, re.M):
        out.append(code[:m.start()] + re.sub(r'(?m)^    ', '', m.group(3)) + code[m.end():])
    for c in [code] + out[:2]:
        d = re.sub(r'\n +return;(\n +break;)', r'\1', c)
        if d != c:
            out.append(d)
            out.append(re.sub(r'\n +default:\n +break;(?=\n +\}\n\}$)', '', d))
    return [c for c in dict.fromkeys(out) if c != code][:8]


def case_orders(decls, code):
    """[code]: a switch's cases in another order. The lift has them as laid
    out; GCC puts a body it falls into from the jump table first, often the
    source's last one (fn_0049d530), or lays out short ones backwards."""
    out = []
    for m in re.finditer(r'^( *)switch \(.*\) \{\n((?s:.*?))^\1\}\n', code, re.M):
        pad, body = m.group(1), m.group(2)
        groups, head = [], True
        for l in body.split('\n')[:-1]:
            is_head = re.match(rf'{pad}(case -?\w+|default):', l) is not None
            if is_head and not head or not groups:
                groups.append([])
            groups[-1].append(l)
            head = is_head
        if not 2 <= len(groups) <= 24 or any(not re.fullmatch(r' +(break|return\b.*|goto .*);', g[-1]) for g in groups):
            continue
        last = [g for g in groups if g[0].strip() == 'default:']
        rest = [g for g in groups if g not in last]

        def key(g):
            q = re.match(r' +case (-?\w+):', g[0])
            return int(q.group(1), 0) if q else 1 << 40
        # GCC lays the bodies out in the jump table's order, but for the one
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
        for o in orders:
            out.append(code[:m.start(2)] + '\n'.join(l for g in o for l in g) + '\n' + code[m.end(2):])
    return [c for c in dict.fromkeys(out) if c != code][:24]


def case_results(decls, code):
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


def case_splits(decls, code):
    """[code]: case labels that share a body given one each, in the order of
    their values: GCC joins equal bodies, and lays them out by the first
    (fn_00039ba4). All of them, then each group alone."""
    out = []
    for m in re.finditer(r'^( *)switch \(.*\) \{\n((?s:.*?))^\1\}\n', code, re.M):
        pad, body = m.group(1), m.group(2)
        groups, head = [], True
        for l in body.split('\n')[:-1]:
            is_head = re.match(rf'{pad}(case -?\w+|default):', l) is not None
            if is_head and not head or not groups:
                groups.append([[], []])
            groups[-1][0 if is_head else 1].append(l)
            head = is_head
        if any(len(b) > 8 or not b or not re.fullmatch(r' +(break|return\b.*|goto .*);', b[-1]) for _, b in groups):
            continue
        many = [i for i, (h, _) in enumerate(groups) if len(h) > 1]
        if not many or sum(len(h) for h, _ in groups) > 40:
            continue
        for which in [many] + ([[i] for i in many[:4]] if len(many) > 1 else []):
            new = []
            for i, (h, b) in enumerate(groups):
                new += [([x], b) for x in h] if i in which else [(h, b)]

            def key(g):
                q = re.match(r' +case (-?\w+):', g[0][0])
                return int(q.group(1), 0) if q else 1 << 40
            new.sort(key=key)
            out.append(code[:m.start(2)] + '\n'.join(l for h, b in new for l in h + b) + '\n' + code[m.end(2):])
    return out[:10]


def case_values(decls, code):
    """[code]: `switch ((x + K))`, the bias GCC takes off the lowest case,
    as switch (x) with the source's values; of a u8 or u16, whose sum wraps
    (fn_00b7748c: x + 127 is x - 0x81), the parameter typed so as well."""
    out = []
    for m in re.finditer(r'^( *)switch \(\((.*) \+ (-?\d+)\)\) \{\n((?s:.*?))^\1\}\n', code, re.M):
        pad, x, k, body = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        for mask, ty in ((None, None), (0xFF, 'u8'), (0xFFFF, 'u16')):
            if mask is None and k > 0 and not re.search(r'case -', body):
                pass
            val = lambda q: f'{q.group(1)}case {(int(q.group(2), 0) - k) & mask if mask else int(q.group(2), 0) - k}:'
            b = re.sub(rf'(?m)^({pad})case (-?\w+):', val, body)
            c = code[:m.start()] + f'{pad}switch ({x}) {{\n' + b + f'{pad}}}\n' + code[m.end():]
            out.append(c)
            if ty:
                out.append(c.replace(f'switch ({x}) {{', f'switch (({ty})({x})) {{', 1))
                if re.fullmatch(r'a\d+', x):
                    out.append(re.sub(rf'\b(?:int|u32|void\*) {x}\b', f'{ty} {x}', c, count=1))
    for m in re.finditer(r'(?m)^( *)switch \((\(a\d+\)|a\d+)\) \{', code):
        for ty in ('u8', 'u16'):                       # an int narrowed for the switch (fn_003e335c)
            out.append(code[:m.start()] + f'{m.group(1)}switch (({ty}){m.group(2)}) {{' + code[m.end():])
    return [c for c in dict.fromkeys(out) if c != code][:12]


_OF_CAST = re.compile(r'\((?:int|u32|u16|u8|short|void\*|char\*|unsigned int|unk_\w+\*|srec_\w+\*)\)')


def _bare(x):
    """x without casts and brackets, to compare two texts of one value."""
    return re.sub(r'[()\s]', '', _OF_CAST.sub('', x))


def _strip_ends(ls):
    return [y.strip() for y in ls]


def outer_fors(decls, code):
    """[code]: a counted loop in either shape GCC turns it into,
    `if (N) { i = 0; do { ..; i++; p += K; } while (N != i); }` and
    `for (;;) { ..; if (i + 1 == N) break; i++; p += K; }`, as
    for (i = 0; i < N; i++, p += K) for any N that is the same text in the
    guard and the test (fn_004304e0). Innermost loops first, then all."""
    def one(code, skip, kind):
        """The skip-th loop that has this shape rewritten, or None."""
        lines = code.split('\n')
        seen = 0
        for h, x in sorted(enumerate(lines), key=lambda t: -(len(t[1]) - len(t[1].lstrip()))):
            m = re.fullmatch(r'( +)(do|for \(;;\)) \{', x)
            if not m:
                continue
            pad = m.group(1)
            e = next((k for k in range(h + 1, len(lines)) if lines[k].startswith(pad + '}')), None)
            if e is None:
                continue
            step = re.compile(rf'^{pad}    (v\d+) = \(?.*$')
            t, steps = e, []
            while t > h + 1 and (q := re.fullmatch(rf'{pad}    (v\d+) = (.*);', lines[t - 1])) and re.fullmatch(rf'{q.group(1)}\+-?\d+', _bare(q.group(2))):
                steps.insert(0, (q.group(1), int(_bare(q.group(2)).split('+')[1]), lines[t - 1]))
                t -= 1
            while t > h + 1 and (q := re.fullmatch(rf'{pad}    (srec_\w+\*? )?(v\d+)\+\+;', lines[t - 1])):
                steps.insert(0, (q.group(2), 'pp', lines[t - 1]))
                t -= 1
            ones = [v for v, k, _ in steps if k == 1]
            if not ones:
                continue
            final = []
            if m.group(2) == 'do':
                c = re.fullmatch(rf'{re.escape(pad)}\}} while \((.*) (!=|<|>) (.*)\);', lines[e])
                if not c:
                    continue
                a, b = _bare(c.group(1)), _bare(c.group(3))
                i, n = (a, c.group(3)) if a in ones else (b, c.group(1)) if b in ones else (None, None)
            else:
                if t - 1 <= h or lines[t - 1] != pad + '    }':
                    continue
                g = next((k for k in range(t - 2, h, -1) if lines[k].startswith(pad + '    if (')), None)
                c = g and re.fullmatch(rf'{pad}    if \((.*) == (.*)\) \{{', lines[g])
                if not c or lines[t - 2].strip() != 'break;':
                    continue
                a, b = _bare(c.group(1)), _bare(c.group(2))
                i, n = next(((v, c.group(2)) for v in ones if a == v + '+1'), next(((v, c.group(1)) for v in ones if b == v + '+1'), (None, None)))
                final = [y[8:] for y in lines[g + 1:t - 2] if i is None or not re.match(rf' *{i} = ', y)]
                t = g
            if i is None or i in _bare(n):
                continue
            first, init = h, []
            while first > 0 and re.fullmatch(rf'{pad}\w+ = .*;', lines[first - 1]):
                first -= 1
                init.insert(0, lines[first])
            zero = next((y for y in init if re.match(rf' *{i} = ', y)), None)
            if zero is None or _bare(zero.split(' = ', 1)[1].rstrip(';')) != '0':
                continue
            if seen < skip:
                seen += 1
                continue
            nn = _bare(n)
            up = first - 1
            q = re.fullmatch(rf'{pad[4:]}if \((.*) (!=|>) (.*)\) \{{', lines[up]) if len(pad) > 4 and up > 0 else None
            guard = q is not None and _bare(q.group(1)) == nn and _bare(q.group(3)) == '0'
            sign = 'int' if q is not None and guard and q.group(2) == '>' and '(u32)' not in q.group(1)[:5] else 'u32'
            if kind == 1:
                sign = 'int' if sign == 'u32' else 'u32'
            op = '!=' if kind == 2 else '<'
            more = [y for v, k, y in steps if v != i]
            if kind == 0:                              # an integer cursor counted on as one
                more = [f'{pad}    {v} += {k};' if k != 'pp' and re.search(rf'(?m)^    (?:u32|int) {v};$', code) else y
                        for v, k, y in steps if v != i]
            inc = f'{i}++' + ''.join(', ' + y.strip().rstrip(';') for y in more) if kind != 3 else f'{i}++'
            head = f'{pad}for ({i} = 0; ({sign})({i}) {op} ({sign})({n}); {inc}) {{'
            body = lines[h + 1:t] + (more if kind == 3 else [])
            if sign == 'u32':                          # the counter's own type (cmpw's operand order)
                lines = [re.sub(rf'^    int {i};$', f'    u32 {i};', y) for y in lines]
            new = [y for y in init if y is not zero] + [head] + body + [pad + '}'] + [pad + y.strip() for y in final]
            if not guard:
                return '\n'.join(lines[:first] + new + lines[e + 1:])
            c2 = next((k for k in range(e + 1, len(lines)) if lines[k].startswith(pad[4:] + '}')), None)
            if c2 is None:
                return None
            post, stop, other = lines[e + 1:c2], c2 + 1, []
            if lines[c2] == pad[4:] + '} else {':
                c3 = next((k for k in range(c2 + 1, len(lines)) if lines[k] == pad[4:] + '}'), None)
                if c3 is None:
                    return None
                other, stop = lines[c2 + 1:c3], c3 + 1
            elif lines[c2] != pad[4:] + '}':
                return None
            new = [y[4:] for y in new + (post or [])]
            if other and not post and not final:
                new += [y[4:] for y in other]
            return '\n'.join(lines[:up] + new + lines[stop:])
        return None
    out = []
    for kind in (0, 1, 3, 2):
        cur, n = code, 0
        while n < 6 and (nxt := one(cur, 0, kind)) is not None:
            cur, n = nxt, n + 1
            if n == 1 or n == 2:
                out.append(cur)
        if n > 2:
            out.append(cur)
    for skip in (1, 2):
        y = one(code, skip, 0)
        if y:
            out.append(y)
    return [c for c in dict.fromkeys(out) if c != code][:12]


def loop_conditions(decls, code):
    """[code]: `for (..; A; ..) { if (X == 0) { break; } ..` as
    for (..; A && X != 0; ..) (fn_001314a8), and `while (A) { if (B) break;`."""
    out = []
    flip = {'==': '!=', '!=': '==', '<': '>=', '>=': '<', '>': '<=', '<=': '>'}
    for m in re.finditer(r'(?m)^( +)for \(([^;\n]*); ([^;\n]+); ([^\n]*)\) \{\n((?:\1    if \(.* (?:==|!=|<|>|<=|>=) .*\) \{\n\1        break;\n\1    \}\n)+)', code):
        pad = m.group(1)
        conds = re.findall(r'if \((.*)\) \{', m.group(5))
        text = m.group(3)
        for c in conds:
            q = re.fullmatch(r'(.*) (==|!=|<=|>=|<|>) (.*?)', c)
            if q is None:
                break
            text += f' && {q.group(1)} {flip[q.group(2)]} {q.group(3)}'
        else:
            out.append(code[:m.start()] + f'{pad}for ({m.group(2)}; {text}; {m.group(4)}) {{\n' + code[m.end():])
            y = re.sub(r'\(int\)\(([\w>()+*, -]*?)\) != \(int\)\(0\)$', r'\1', text)
    return list(dict.fromkeys(out))[:8]


def single_copies(decls, code):
    """[code]: `vX = E;` whose only use is a plain copy `vY = (T)(vX);` a few
    lines on, assigned straight to vY (fn_004304e0); each alone, then all."""
    def one(c, skip):
        for m in re.finditer(r'(?m)^( +)(v\d+) = \([\w*]+\)\((v\d+)\);\n', c):
            x = m.group(3)
            uses = re.findall(rf'\b{x}\b', c)
            d = list(re.finditer(rf'(?m)^ +{x} = (.*);\n', c[:m.start()]))
            if len(uses) != 3 or len(d) != 1 or c[d[0].end():m.start()].count('\n') > 6 or not re.search(rf'(?m)^ +[\w*]+ {x};$', c):
                continue
            if skip:
                skip -= 1
                continue
            line = f'{m.group(1)}{m.group(2)} = {d[0].group(1)};\n'
            c = c[:d[0].start()] + c[d[0].end():m.start()] + line + c[m.end():]
            return re.sub(rf'(?m)^ +[\w*]+ {x};\n', '', c, count=1)
        return None
    out = [y for k in range(4) if (y := one(code, k))]
    cur, n = code, 0
    while n < 8 and (y := one(cur, 0)):
        cur, n = y, n + 1
    return list(dict.fromkeys(([cur] if n > 1 else []) + out))


def aligned_locals(code):
    """[code]: local arrays of words aligned to 8 bytes, or 16: a buffer the
    original declared as bytes (fn_00a7ea40, a vsnprintf wrapper)."""
    pat = re.compile(r'^(    (?:u32|int|float|u16|u8|char) \w+\[\d+\])(;)$', re.M)
    if not pat.search(code):
        return []
    return [pat.sub(lambda m: f'{m.group(1)} __attribute__((aligned({n})));', code) for n in (8, 16)]


def local_shifts(code):
    """[code]: every use of the local l, (char*)&l + K, 8 bytes lower or
    higher with l the same size: the object is there and the padding on its
    other side (fn_0084c4e0)."""
    m = re.search(r'^    char l\[(\d+)\]', code, re.M)
    pat = re.compile(r'\(\(char\*\)&l \+ (\d+)\)')
    at = [int(x) for x in pat.findall(code)]
    if not m or not at or len(at) != len(re.findall(r'\bl\b', code)) - 1:
        return []
    out = []
    for k in (-8, 8, -16, 16):
        if min(at) + k >= 0 and max(at) + k < int(m.group(1)):
            out.append(pat.sub(lambda q: f'((char*)&l + {int(q.group(1)) + k})', code))
    return out


def shared_addresses(code):
    """[code]: an address used twice in one statement, f(X + 304, FIELD(u32,
    X + 304, 404)), held in a variable first (fn_0086b3ec: 404(r3), not
    708(r9))."""
    lines = code.split('\n')
    out = []
    n = max([int(y) for y in re.findall(r'\bv(\d+)\b', code)] or [0]) + 1
    decl = next((i for i, x in enumerate(lines) if i and not re.match(r'^    [\w ]+\*? \w+(?:\[\d+\])?;$', x)), 1)
    for i, x in enumerate(lines):
        if not x.endswith(';') or i < decl or 'for (' in x:
            continue
        for e in dict.fromkeys(re.findall(r'FIELD\([\w ]+\*?, ((?:\(char\*\))?[^,()]*(?:\([^()]*\))?[^,()]* \+ -?\d+), \d+\)', x)):
            if x.count(e) < 2 or not _balanced(e):
                continue
            pad = re.match(r' *', x).group(0)
            y = x.replace(e, f'v{n}')
            out.append('\n'.join(lines[:decl] + [f'    void* v{n};'] + lines[decl:i] + [f'{pad}v{n} = (void*)({e});', y] + lines[i + 1:]))
    return list(dict.fromkeys(out))[:6]


def _addr_arrays(decls, code):
    """[(decls, code)]: every access FIELD(T, B + (scaled index + K1), K2)
    written as an element of a member array, ((S*)(B))->x[i][j].v: one
    dimension per scale (each a multiple of the next), the innermost record
    holding the members read at that stride. GCC sign-extends such an index
    and adds the base in 64 bits (extsw; add), with the 16-byte part of the
    members' offsets in the index and the rest in the displacement; a
    struct inside another adds the two rests, so K2 can be 16 or more
    (fn_00577488, fn_0039a2a8). The integer sum of the lift is added in 32
    bits instead (add; clrldi). Accesses alone, then with the addresses;
    int parameters used as a base kept, or taken as void*."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    nodes = _aa_nodes(code)
    if not nodes:
        return []
    out = []
    for mode in (0, 1):
        use = [n for n in nodes if n[2] in _AA_SIZE or (mode and n[2] is None)]
        if mode and len(use) == sum(n[2] in _AA_SIZE for n in nodes):
            break
        groups = {}
        for n in use:
            terms = {}
            for k, t in n[5]:
                terms.setdefault(k, []).append(t)
            scales = tuple(sorted(terms, reverse=True))
            if any(a % b for a, b in zip(scales, scales[1:])) or scales[0] > 1 << 20:
                continue
            groups.setdefault((n[3], scales), []).append((n, [' + '.join(terms[s]) for s in scales]))
        new, edits, n_ = list(decls), [], 0
        bases = set()
        for (base, scales), items in groups.items():
            last = scales[-1]
            acc = [(n[4], n[6], _AA_SIZE.get(n[2], 0)) for n, _ in items]
            if min(k1 + k2 for k1, k2, _ in acc) < 0:
                continue
            dims = ''.join(f'[{a // b}]' for a, b in zip(scales, scales[1:]))
            plain = all(z in (0, last) for *_, z in acc) and len({n[2] for n, _ in items if n[2]}) <= 1 \
                and (any(n[2] for n, _ in items) or last in (1, 2, 4, 8))
            if plain:
                # an array of T: one struct per offset
                sub = {}
                for it in items:
                    sub.setdefault(it[0][4] + it[0][6], []).append(it)
                for k, its in sub.items():
                    n = next((i[0] for i in its if i[0][2]), None)
                    t = n[2] if n else {1: 'u8', 2: 'u16', 4: 'u32', 8: 'u64'}.get(last)
                    if t is None:
                        continue
                    k1, k2 = (n[4], n[6]) if n else (k & ~15, k & 15)
                    name = f'aa_{m0.group(1)}_{n_}'
                    n_ += 1
                    split = next((s for s in range(k - (k % last), -1, -last) if (s & ~15) + ((k - s) & ~15) == k1), None) \
                        if k & ~15 != k1 else None
                    pad = lambda v, w: f'char p{w}[{v}]; ' if v else ''
                    shift = 0
                    if k & ~15 != k1 and (split is None or k1 & 15) and k1 >= 0:
                        # a constant in the index: x[i - 1] of an array one
                        # element further (fn_00396ca8: 3775 + 10)
                        for c in sorted(range(-64, 65), key=abs):
                            p_ = k - c * last
                            if c and p_ >= 0 and (p_ & ~15) + c * last == k1:
                                shift, k, split = c, p_, None
                                break
                    if split is None:
                        new.append(f'struct {name} {{ {pad(k, 0)}{t} x[1]{dims}; }};')
                        path = 'x'
                    else:
                        new.append(f'struct {name} {{ {pad(split, 0)}struct {{ {pad(k - split, 1)}{t} x[1]{dims}; }} s; }};')
                        path = 's.x'
                    for n, idx in its:
                        if shift:
                            idx = idx[:-1] + [f'{idx[-1]} + {shift}' if shift > 0 else f'{idx[-1]} - {-shift}']
                        ref = f'(({name}*)({base}))->{path}' + ''.join(f'[{i}]' for i in idx)
                        edits.append((n[0], n[1], f'({ref})' if n[2] else f'(void*)(&{ref})'))
                    bases.add(base)
                continue
            real = [a for a in acc if a[2]] or acc
            types = {n[2] for n, _ in items}
            z = _AA_SIZE.get(next(iter(types))) if len(types) == 1 else None
            if z and all(n[4] & 15 for n, _ in items) and last % z == 0:
                # x[i * 4 - 1]: one element before the record (fn_0040be4c, 2924 + 12)
                done = []
                for n, idx in items:
                    for c in sorted(range(-64, 65), key=abs):
                        p_ = n[4] + n[6] - c * z
                        if c and p_ >= 0 and (p_ & ~15) + c * z == n[4]:
                            done.append((n, idx, c, p_))
                            break
                if len(done) == len(items) and len({d[3] for d in done}) == 1:
                    name = f'aa_{m0.group(1)}_{n_}'
                    n_ += 1
                    new.append(f'struct {name} {{ ' + (f'char p0[{done[0][3]}]; ' if done[0][3] else '') + f'{done[0][0][2]} x[1]; }};')
                    for n, idx, c, _ in done:
                        flat = ' + '.join(f'({i}) * {k // z}' for i, k in zip(idx, scales))
                        edits.append((n[0], n[1], f'((({name}*)({base}))->x[{flat} {"+" if c > 0 else "-"} {abs(c)}])'))
                    bases.add(base)
                    continue
            least = min(4, last & -last)
            s = _aa_start(real, last, least)
            if s is None:
                continue
            fields = {}
            for n, _ in items:
                if n[2]:
                    fields.setdefault(n[4] + n[6] - s, n[2])
            body, at, bad = [], 0, False
            for o in sorted(fields):
                if o < at or o + _AA_SIZE[fields[o]] > last:
                    bad = True
                    break
                if o > at:
                    body.append(f'char q{at}[{o - at}];')
                body.append(f'{fields[o]} f{o};')
                at = o + _AA_SIZE[fields[o]]
            if bad or any(n[2] and fields[n[4] + n[6] - s] != n[2] for n, _ in items):
                continue
            if at < last:
                body.append(f'char q{at}[{last - at}];')
            name = f'aa_{m0.group(1)}_{n_}'
            n_ += 1
            new.append(f'struct {name} {{ ' + (f'char p0[{s}]; ' if s else '') + 'struct { ' + ' '.join(body) + f' }} x[1]{dims}; }};')
            for n, idx in items:
                ref = f'(({name}*)({base}))->x' + ''.join(f'[{i}]' for i in idx)
                if n[2]:
                    edits.append((n[0], n[1], f'({ref}.f{n[4] + n[6] - s})'))
                elif n[4] + n[6] == s:
                    edits.append((n[0], n[1], f'(void*)(&{ref})'))
                elif n[4] + n[6] - s in fields:
                    edits.append((n[0], n[1], f'(void*)(&{ref}.f{n[4] + n[6] - s})'))
            bases.add(base)
        # an access inside another's index or base: the inner ones stay
        edits.sort()
        keep, end = [], -1
        for e in edits:
            if e[0] >= end:
                keep.append(e)
                end = e[1]
        if not keep:
            continue
        text = code
        for a, b, r in reversed(keep):
            text = text[:a] + r + text[b:]
        first, rest = text.split('\n', 1)
        typed = first
        for b in bases:
            if re.fullmatch(r'a\d', b):
                typed = re.sub(rf'\bint {b}\b', f'void* {b}', typed)
        if typed != first:
            out.append((new, typed + '\n' + rest))
        out.append((new, text))
    return out


def typed_vars(code):
    """[code] with one int, u32 or void* local declared as another of these."""
    out = []
    for m in re.finditer(r'^    (int|u32|void\*|u8|u16) ([tv]\d+);$', code, re.M):
        v = m.group(2)
        narrow = [t for t in ('u16', 'u8', 'short', 'signed char') if re.search(rf'\({t}\)\((?:\(int\))?\(?{v}\)', code)]
        for t in ('int', 'u32', 's8', 's16') if m.group(1) in ('u8', 'u16') else tuple(narrow) + ('int', 'u32'):
            if t != m.group(1):
                out.append(code[:m.start(1)] + t + code[m.end(1):])
    return out


def statement_moves(code):
    """[code]: each simple statement moved up or down by one to three
    places among the simple statements beside it."""
    lines = code.split('\n')
    simple = re.compile(r'^( +)(?!return\b|if\b|for\b|while\b|do\b|switch\b|case\b|default\b|goto\b|break\b|continue\b|else\b)[^\s}].*;$')
    decl = re.compile(r'^    [\w ]+\*? \w+(?:\[\d+\])?(?: __attribute__.*)?;$')
    ok = [bool(simple.match(x)) and not decl.match(x) for x in lines]
    out = []
    for step in (1, 2, 3):
        for i in range(len(lines)):
            if not ok[i]:
                continue
            for j in ((i + step,) if step == 1 else (i + step, i - step)):
                a, b = min(i, j), max(i, j)
                if a < 0 or b >= len(lines) or not all(ok[a:b + 1]):
                    continue
                ind = len(lines[i]) - len(lines[i].lstrip())
                if any(len(lines[x]) - len(lines[x].lstrip()) != ind for x in range(a, b + 1)):
                    continue
                n = lines[:]
                n.insert(j, n.pop(i))
                v = re.match(r'\s*([tv]\d+) = ', lines[i])
                if v and any(re.search(rf'\b{v.group(1)}\b', lines[x]) for x in range(a, b + 1) if x != i):
                    continue
                out.append('\n'.join(n))
    return list(dict.fromkeys(out))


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
            # GCC takes the alignment from the pointer's type: words need u32*;
            # a cast address of a local gets a register of its own
            def at(b, o):
                if b[0] == '&' and (o == 0 or f'{b[1:]}.f_{o:x}' in code):
                    return f'{b}.f_{o:x}' if o else b
                if f'{b}->f_{o:x}' in code:
                    return f'&{b}->f_{o:x}'
                return ('' if size == 1 else '(u32*)') + (f'((char*){b} + {o})' if o else f'(char*){b}')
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


def _step_offset(text):
    """The offset from a0 of a lifted address expression, or None."""
    x = re.sub(r'\(\w+\*\)', '', text)
    x = re.sub(r'&a0->f_([0-9a-f]+)', lambda m: str(int(m[1], 16)), x)
    x = re.sub(r'\ba0\b', '0', x)
    return eval(x) if re.fullmatch(r'[\d+() ]+', x) else None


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
    for m in re.finditer(r'\(void\*\)\(', rest):
        depth, e = 1, m.end()
        while depth and e < len(rest):
            depth += {'(': 1, ')': -1}.get(rest[e], 0)
            e += 1
        inner = rest[m.end():e - 1]
        if (not sites or m.start() >= sites[-1][1]) and re.search(r'\ba0\b', inner):
            o = _step_offset(inner)
            if o is not None:
                sites.append((m.start(), e, o))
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


def library_shapes(r):
    """[(name, code, declarations)]: the forms vmath gives a lifted function
    (decls, code, calls), with its vectors and matrices as record members
    of their own types too."""
    import vmath
    cut = '\n/* cut */\n'
    bases = [('', list(r[0]), r[1])]
    both = vmath.vector_members(cut.join(list(r[0]) + [r[1]])).split(cut)
    if both[-1] != r[1]:
        bases.append(('v', both[:-1], both[-1]))
    shapes = [(p + n, c, d) for p, d, x in bases for n, c in vmath.shapes(x)]
    for name, code, decls in list(shapes):
        both = vmath.typed_members(cut.join(list(decls) + [code])).split(cut)
        if both[-1] != code:
            shapes.append((name + 'M', both[-1], both[:-1]))
    for name, code, decls in list(shapes):
        for k, back in (('L', False), ('Lr', True)):
            both = vmath.frame_vectors(cut.join(list(decls) + [code]), back).split(cut)
            if both[-1] != code and all(c != both[-1] for _, c, _ in shapes[-2:]):
                shapes.append((name + k, both[-1], both[:-1]))
    return [(n, c, ['#include "wkc2_vmath.h"'] + list(d) if vmath.CALL.search(c + ' '.join(d)) and not any('wkc2_vmath.h' in x for x in d) else list(d))
            for n, c, d in shapes]


def relifts(address, W, first):
    """[(name, (decls, code, calls))]: the function lifted again with one
    callee taking one to three more arguments than it reads: the caller
    still sets them (fn_004e3e4c, `li r5,-1`; fn_002e4090 passes its own
    a0 to a function that ignores it)."""
    from lift import callee_address, lift
    size = W['functions'][address]
    words = struct.unpack(f'>{size // 4}I', W['orig'].read(address, size))
    base = W['arity']
    out = []
    from lift import vector_constants
    if re.search(r'\bvec_|\bvsplat\(', first[1]) or vector_constants(address, words):       # every vector operation in a variable, in the original's order
        import lift as L_
        keep, L_.VEC_LONG = L_.VEC_LONG, 0
        try:
            r = lift(address, words, base)
        except Exception:
            r = None
        finally:
            L_.VEC_LONG = keep
        if r and r[1] != first[1]:
            out.append(('vec_vars', r))
        import vmath
        seen = set()
        for lib in (1, 2):                             # the library's inline functions in place of their operations
            for as_float in (False, True):
                L_.VEC_LIB, L_.FLOAT_RESULT = lib, as_float
                try:
                    r = lift(address, words, base)
                except Exception:
                    r = None
                finally:
                    L_.VEC_LIB, L_.FLOAT_RESULT = 0, False
                for name, code, decls in library_shapes(r) if r else ():
                    if (code, tuple(decls)) not in seen and code != first[1]:
                        seen.add((code, tuple(decls)))
                        out.append((f'vec{lib}_{name}' + 'f' * as_float, (decls, code, r[2])))
    elif 'vec' in first[1]:                            # matrices only copied (fn_00b69728)
        import vmath
        if vmath.copies(vmath.vector_members(first[1])) != first[1]:
            out += [(f'vec0_{name}', (decls, code, first[2])) for name, code, decls in library_shapes(first) if code != first[1]]
    facts = pure_facts(*first)[:1]
    for base, mark in [(first, '')] + [(f, 'p') for f in facts]:
        out += [(f'predicate_tests{mark}{i}', (d, c, base[2])) for i, (d, c) in enumerate(predicate_tests(base[0], base[1])[:6])]
        if mark:
            out += [(f'null_pointers{mark}{i}', v) for i, v in enumerate(null_pointers(*base)[:4])]
            out += [(f'argument_cursors{mark}{i}', (*v, base[2])) for i, v in enumerate(argument_cursors(base[0], base[1])[:3])]
    out += [(f'shared_tails{i}', (d, c, first[2])) for i, (d, c) in enumerate(shared_tails(first[0], first[1])[:2])]
    out += [(f'forgotten_returns{i}', (d, c, first[2])) for i, (d, c) in enumerate(forgotten_returns(first[0], first[1])[:1])]
    out += [(f'pure_facts{i}', v) for i, v in enumerate(pure_facts(*first))]
    out += [(f'null_pointers{i}', v) for i, v in enumerate(null_pointers(*first))]
    out += [(f'value_returns{i}', v) for i, v in enumerate(value_returns(*first, address))]
    from handles import versions as handle_versions
    out += handle_versions(*first)
    import lift as L_
    if L_.FLOAT_HINT.get(address) and not re.match(r'(float|double) ', first[1]):
        L_.FLOAT_RESULT = True
        try:
            r = lift(address, words, base)
        except Exception:
            r = None
        finally:
            L_.FLOAT_RESULT = False
        if r and r[1] != first[1]:
            out.append(('float_result', r))
    # a counted search with its first test back inside the loop
    flat = L_.unpeeled(words)
    if flat is not None:
        for ws in (flat, L_.relayout(flat)):
            try:
                r = ws and lift(address, ws, base)
            except Exception:
                r = None
            if r:
                if r[1] != first[1]:
                    out.append(('unpeeled', r))
                break
    # a parameter shifted as a 64-bit value is a u8 or u16: only those can't
    # overflow 32 bits (fn_005e8bf0, rldicr r4,r4,2,61)
    wide = set(re.findall(r'\(unsigned long long\)\((a\d)\) <<', first[1]))
    if wide:
        head, rest = first[1].split('\n', 1)
        for t in ('u8', 'u16'):
            h, r = head, rest
            for a in wide:
                h = re.sub(rf'\b(?:int|u32) {a}\b', f'{t} {a}', h)
                r = r.replace(f'(unsigned long long)({a}) <<', f'(int)({a}) <<')
            out.append((f'index_{t}', (first[0], h + '\n' + r, first[2])))
    for target in sorted({callee_address(k) for k in first[2]})[:6]:
        for more in (1, 2, 3):
            def arity(t, target=target, more=more):
                r = base(t)
                return (r[0] + more, *r[1:]) if t == target and r[0] + more <= 8 else r
            try:
                r = lift(address, words, arity)
            except Exception:
                r = None
            if r:
                out.append((f'args{more}', r))
    return out


def dead_args(decls, code, calls, address):
    """[(decls, code, calls)]: a constant the original loads into an
    argument register just before a call although the callee never reads it
    (`li r5,-1` before fn_0001ff38, fn_004e3e4c): the call gets it, with an
    uninitialized variable for the registers skipped."""
    import permute as P
    from lift import _call_spans, callee_address, callee_name
    size = P._W['functions'][address]
    words = struct.unpack(f'>{size // 4}I', P._W['orig'].read(address, size))
    found = {}
    for i, w in enumerate(words):
        if w >> 26 != 18 or w & 2:
            continue
        d = w & 0x3fffffc
        target = address + 4 * i + (d - 0x4000000 if d & 0x2000000 else d)
        consts, seen = {}, set()
        for j in range(i - 1, -1, -1):
            x = words[j]
            op = x >> 26
            if op in (16, 18) or op == 19:
                break
            rt, ra = (x >> 21) & 31, (x >> 16) & 31
            if op == 14 and ra == 0 and 3 <= rt <= 10 and rt not in seen:
                consts[rt - 3] = (x & 0xffff) - (0x10000 if x & 0x8000 else 0)
            seen |= {rt, ra, (x >> 11) & 31}
        found.setdefault(target, []).append(consts)
    out = []
    for key, (rtype, types, local) in calls.items():
        sites = found.get(callee_address(key))
        spans = _call_spans(code, callee_name(key, local))
        if not sites or len(sites) != len(spans) or any(len(a) != len(types) for _, _, a in spans):
            continue
        n = len(types)
        for last in sorted({k for c in sites for k in c if k >= n}):
            if not all(last in c for c in sites):
                continue
            text, undef = code, False
            for (s, e, a), c in reversed(list(zip(spans, sites))):
                new = list(a)
                for k in range(n, last + 1):
                    if k in c:
                        new.append(f'(int)({c[k]})')
                    else:
                        new.append('_u')
                        undef = True
                text = text[:s] + f'{callee_name(key, local)}({", ".join(new)})' + text[e:]
            if undef:
                head, rest = text.split('\n', 1)
                text = head + '\n    int _u;\n' + rest
            k2 = dict(calls)
            k2[key] = (rtype, tuple(types) + ('int',) * (last + 1 - n), local)
            out.append((decls, text, k2))
    return out


_PATH = re.compile(r'(?:\(&\w+\)|(?<![\w.>)])[agtv]\w*\d)(?:(?:->|\.)f_\w+)+')


def common_temps(code):
    """[code]: a memory value (a member path or a FIELD) read two or more
    times held in a variable set just before the statement that reads it
    first (fn_005ef1f4: a pointer tested, then passed to a call)."""
    lines = code.split('\n')
    exprs = {}
    for m in _PATH.finditer(code):
        exprs.setdefault(m.group(0), []).append(m.start())
    for m in re.finditer(r'\bFIELD\(', code):
        j = _close(code, m.end() - 1)
        if j:
            exprs.setdefault(code[m.start():j], []).append(m.start())
    out = []
    starts, n = [], 0
    for x in lines:
        starts.append(n)
        n += len(x) + 1
    for e, at in sorted(exprs.items(), key=lambda kv: -len(kv[1])):
        # reads only: not the target of an assignment
        reads = [p for p in at if not re.match(re.escape(e) + r' = ', code[p:]) and code[max(0, p - 2):p] != '(&' and code[p - 1:p] != '&']
        if len(reads) < 2 and not (reads and len(at) == 1 and re.match(r'\s*(?:if|return)', lines[code.count('\n', 0, reads[0])])):
            continue
        i = code.count('\n', 0, reads[0])
        if i == 0 or re.match(r'\s*(?:\}|for|while|case|default)', lines[i]):
            continue
        end = next((p for p in at if p not in reads and p > reads[0]), len(code))
        ind = re.match(r' *', lines[i]).group(0)
        text = code
        for p in sorted((p for p in reads if p < end), reverse=True):
            text = text[:p] + 'c_' + text[p + len(e):]
        ls = text.split('\n')
        ls.insert(i, f'{ind}__typeof__({e}) c_ = {e};')
        out.append('\n'.join(ls))
        if len(out) >= 10:
            break
    return [x.replace('c_', _fresh(code)) for x in out]


def _fresh(code):
    n = 0
    while f'c{n}_' in code:
        n += 1
    return f'c{n}_'


def _sums(code):
    """[(start, middle start, middle end, end)] of each A + B in parentheses,
    split at its last top-level plus."""
    out = []
    for m in re.finditer(r'\(', code):
        j = _close(code, m.start())
        if not j or j - m.start() < 6:
            continue
        inner = code[m.end():j - 1]
        depth = 0
        cut = None
        for i, ch in enumerate(inner):
            if ch in '([':
                depth += 1
            elif ch in ')]':
                depth -= 1
            elif depth == 0 and ch == ',' or ch in '{;\n':
                cut = None
                break
            elif depth == 0 and inner.startswith(' + ', i):
                cut = i
            elif depth == 0 and re.match(r' (?:<<|>>|[-*/%&|^<>=!?:]=?|&&|\|\|) ', inner[i:]):
                cut = None
                break
        if cut:
            out.append((m.end(), m.end() + cut, m.end() + cut + 3, j - 1))
    return out


def swap_adds(code):
    """[code]: the operands of one addition exchanged: GCC adds a pointer
    and an int in the order it meets them (fn_001c37e4)."""
    out = []
    for a, b, c, d in _sums(code):
        x, y = code[a:b], code[c:d]
        if re.fullmatch(r'-?\d+', y):
            continue
        out.append(code[:a] + y + ' + ' + x + code[d:])
    # FIELD(T, A + B, K)
    for m in re.finditer(r'\bFIELD\(', code):
        j = _close(code, m.end() - 1)
        args = _top_split(code[m.end():j - 1]) if j else []
        if len(args) == 3:
            s = _sums('(' + args[1].strip() + ')')
            if s and s[0][0] == 1:
                a, b, c, d = (v - 1 for v in s[0])
                t = args[1].strip()
                if not re.fullmatch(r'-?\d+', t[c:d]):
                    out.append(code[:m.end()] + f'{args[0].strip()}, {t[c:d]} + {t[a:b]}, {args[2].strip()}' + code[j - 1:])
    return list(dict.fromkeys(out))


def narrow_params(code):
    """[code]: an int parameter declared as the narrower type the code cuts
    it to (short, u16, u8, signed char, bool), or as u32 or long long."""
    head, rest = code.split('\n', 1)
    out = []
    for m in re.finditer(r'\b(int|u32) (a\d)\b', head):
        types = []
        for t in ('short', 'signed char', 'u16', 'u8'):
            if re.search(rf'\({t}\)\((?:\(int\))?\(?{m.group(2)}\)', rest):
                types.append(t)
        for t, mask in (('u16', '0xffff'), ('u8', '0xff')):
            if re.search(rf'\(?{m.group(2)}\)+ & {mask}\b', rest) and t not in types:
                types.append(t)
        for t in types + ['bool', 'u8', 'u16', 'short'] + (['u32'] if m.group(1) == 'int' else ['int']) + ['long long']:
            v = head[:m.start(1)] + t + head[m.end(1):] + '\n' + rest
            if v not in out:
                out.append(v)
    return out


_CMP = {'<': '>', '>': '<', '<=': '>=', '>=': '<=', '==': '==', '!=': '!='}


def swap_compares(code):
    """[code]: one comparison's operands exchanged, wherever it stands."""
    out = []
    for m in re.finditer(r' (<=|>=|==|!=|<|>) ', code):
        # the operands: back and forward to the enclosing parentheses or && ||
        a, depth = m.start(), 0
        while a > 0:
            ch = code[a - 1]
            if ch in ')]':
                depth += 1
            elif ch in '([':
                if depth == 0:
                    break
                depth -= 1
            elif depth == 0 and (ch in ',;{}=\n' or code[a - 3:a] in ('&& ', '|| ')):
                break
            a -= 1
        b, depth = m.end(), 0
        while b < len(code):
            ch = code[b]
            if ch in '([':
                depth += 1
            elif ch in ')]':
                if depth == 0:
                    break
                depth -= 1
            elif depth == 0 and (ch in ',;\n?' or code[b:b + 3] in (' &&', ' ||')):
                break
            b += 1
        x, y = code[a:m.start()], code[m.end():b]
        if x.startswith(' ') or not x or not y or '\n' in x + y:
            continue
        out.append(code[:a] + f'{y.strip()} {_CMP[m.group(1)]} {x}' + code[b:])
    return out


def default_assigns(code):
    """[code]: `if (C) { ...; v = A; } else { v = B; }` with B simple, as
    `v = B; if (C) { ...; v = A; }` (and the mirror image); the result set
    first, as `int r = 0; if (...) r = ...; return r;`."""
    from permute import if_blocks
    lines = code.split('\n')
    out = []
    for i, e, c in if_blocks(lines):
        if e is None:
            continue
        for body, other, inv in (((i + 1, e), (e + 1, c), False), ((e + 1, c), (i + 1, e), True)):
            if other[1] - other[0] != 1:
                continue
            one = lines[other[0]].strip()
            m = re.fullmatch(r'([tv]\d+) = (.*);', one)
            if not m or re.search(r'\b(?:fn|stub)_|\bvf\d', m.group(2)) or re.search(rf'\b{m.group(1)}\b', lines[i]):
                continue
            ind = re.match(r' *', lines[i]).group(0)
            if inv:
                m2 = re.fullmatch(r'( *)if \((.*)\) \{', lines[i])
                if not m2:
                    continue
                head = f'{ind}if (!({m2.group(2)})) {{'
            else:
                head = lines[i]
            out.append('\n'.join(lines[:i] + [f'{ind}{one}', head] + lines[body[0]:body[1]] + [f'{ind}}}'] + lines[c + 1:]))
    return out


def split_ifs(code):
    """[code]: `if (a || b) {S}` as nested or repeated ifs, nested ifs with
    nothing else inside as `if (a && b)`."""
    lines = code.split('\n')
    out = []
    from permute import if_blocks
    blocks = if_blocks(lines)
    by = {i: (e, c) for i, e, c in blocks}
    for i, e, c in blocks:
        m = re.fullmatch(r'( *)if \((.*)\) \{', lines[i])
        if not m:
            continue
        if i + 1 in by and by[i + 1][1] == c - 1 and e is None and by[i + 1][0] is None:
            n = re.fullmatch(r' *if \((.*)\) \{', lines[i + 1])
            if n:
                inner = [x[4:] for x in lines[i + 2:c - 1]]
                out.append('\n'.join(lines[:i] + [f'{m.group(1)}if (({m.group(2)}) && ({n.group(1)})) {{'] + inner + lines[c:]))
        # if (a) { if (b) { S; v = A } else { v = B } } else { v = B }
        if e is not None and i + 1 in by and by[i + 1][1] == e - 1 and by[i + 1][0] is not None:
            ie = by[i + 1][0]
            if [x.strip() for x in lines[ie + 1:e - 1]] == [x.strip() for x in lines[e + 1:c]]:
                n = re.fullmatch(r' *if \((.*)\) \{', lines[i + 1])
                if n:
                    out.append('\n'.join(lines[:i] + [f'{m.group(1)}if (({m.group(2)}) && ({n.group(1)})) {{']
                                         + [x[4:] for x in lines[i + 2:ie]] + lines[e:]))
    return out


def typed_globals(decls, code):
    """[(decls, code)]: a global read only through one struct cast,
    ((S*)(g))->x[i], declared as that struct: g.x[i] (GCC then adds the
    index first: fn_00aa7544)."""
    out = []
    for d in decls:
        m = re.fullmatch(r'extern char (g_\w+)\[\];', d)
        if not m:
            continue
        g = m.group(1)
        uses = len(re.findall(rf'\b{g}\b', code))
        for t in sorted(set(re.findall(rf'\(\((\w+)\*\)\(\(?{g}\)?\)\)->', code))):
            pat = rf'\(\({t}\*\)\(\(?{g}\)?\)\)->'
            if len(re.findall(pat, code)) == uses:
                rest = [x for x in decls if x != d]
                out.append((rest + [f'extern {t} {g};'], re.sub(pat, f'{g}.', code)))
                out.append((rest + [f'extern {t} {g}[];'], re.sub(pat, f'{g}->', code)))
    return out


def merge_branches(code):
    """[code]: `if (C) { S(X); return; } S(Y);` or if/else with statements
    that differ in one operand, as that operand picked first: `if (!C) v =
    Y; S(v);`, v the parameter when X is one (fn_003faa20: li r4,0; stb r4)."""
    from permute import if_blocks
    lines = code.split('\n')
    out = []
    for i, e, c in if_blocks(lines):
        m = re.fullmatch(r'( *)if \((.*)\) \{', lines[i])
        if not m:
            continue
        ind = m.group(1)
        if e is not None:
            one, two, end = lines[i + 1:e], lines[e + 1:c], c + 1
            ret = []
        else:
            one = lines[i + 1:c]
            if not one or not one[-1].strip().startswith('return'):
                continue
            n = len(one) - (one[-1].strip() == 'return;')
            two = ['    ' + x for x in lines[c + 1:c + 1 + n]]
            one, end, ret = one[:n], c + 1 + n, []
            if n and end < len(lines) and lines[end].strip() not in ('}', 'return;'):
                continue
        if not one or len(one) != len(two):
            continue
        diff = [k for k in range(len(one)) if one[k] != two[k]]
        if len(diff) != 1 or diff[0] != 0 and any(re.search(r'\b(?:fn|stub)_', x) for x in one[:diff[0]]):
            continue
        a, b = one[diff[0]], two[diff[0]]
        p = 0
        while p < min(len(a), len(b)) and a[p] == b[p]:
            p += 1
        q = 0
        while q < min(len(a), len(b)) - p and a[-1 - q] == b[-1 - q]:
            q += 1
        # widen to whole parenthesised operands
        while p > 0 and a[p - 1] != '(':
            p -= 1
        while q > 0 and a[len(a) - q] != ')':
            q -= 1
        x, y = a[p:len(a) - q], b[p:len(b) - q]
        if not x or not y or x.count('(') != x.count(')') or y.count('(') != y.count(')'):
            continue
        common = [z[4:] for z in one]
        for neg in (True, False):
            u, v = (x, y) if neg else (y, x)
            cond = f'!({m.group(2)})' if neg else m.group(2)
            if re.fullmatch(r'a\d', u):
                w, pre = u, []
            else:
                w, pre = 'mb_', [f'{ind}__typeof__({u}) mb_ = {u};']
            body = list(common)
            body[diff[0]] = a[4:p] + w + a[len(a) - q:]
            out.append('\n'.join(lines[:i] + pre + [f'{ind}if ({cond}) {{', f'{ind}    {w} = {v};', f'{ind}}}'] + body + ret + lines[end:]))
            out.append('\n'.join(lines[:i] + body[:diff[0]] + [a[4:p] + f'({cond}) ? {v} : {u}' + a[len(a) - q:]] + body[diff[0] + 1:] + ret + lines[end:]))
    return out


def ternaries(code):
    """[code]: `if (C) { v = A; } else { v = B; }`, `v = B; if (C) { v = A; }`
    as `v = C ? A : B` (a minimum or maximum then keeps its own compare:
    fn_00ae2424, cmplwi 4096; bge), and returns the same way."""
    out = []
    for m in re.finditer(r'^( *)if \((.*)\) \{\n *([^\n=]+?) = ([^\n]*);\n *\} else \{\n *\3 = ([^\n]*);\n *\}$', code, re.M):
        out.append(code[:m.start()] + f'{m.group(1)}{m.group(3)} = ({m.group(2)}) ? {m.group(4)} : {m.group(5)};' + code[m.end():])
        out.append(code[:m.start()] + f'{m.group(1)}{m.group(3)} = !({m.group(2)}) ? {m.group(5)} : {m.group(4)};' + code[m.end():])
    for m in re.finditer(r'^( *)([tv]\d+) = ([^\n]*);\n *if \((.*)\) \{\n *\2 = ([^\n]*);\n *\}$', code, re.M):
        out.append(code[:m.start()] + f'{m.group(1)}{m.group(2)} = ({m.group(4)}) ? {m.group(5)} : {m.group(3)};' + code[m.end():])
    for m in re.finditer(r'^( *)if \((.*)\) \{\n *return ([^\n]*);\n *\}(?: else \{)?\n *return ([^\n]*);(?:\n *\})?(?=\n\}$)', code, re.M):
        out.append(code[:m.start()] + f'{m.group(1)}return ({m.group(2)}) ? {m.group(3)} : {m.group(4)};' + code[m.end():])
    # GCC folds MIN and MAX only from the plain operands
    more = []
    for v in out:
        w = re.sub(r'\(\((u32|int)\)\((\w+)\) (<=?|>=?) \(\1\)\((-?\w+)\)\) \? \((?:int|u32|void\*)\)\((\w+|-\w+)\) : \((?:int|u32|void\*)\)\((\w+|-\w+)\)',
                   lambda m: f'(({m.group(1)})({m.group(2)}) {m.group(3)} ({m.group(1)})({m.group(4)})) ? ({m.group(1)})({m.group(5)}) : ({m.group(1)})({m.group(6)})', v)
        if w != v:
            more.append(w)
        w = re.sub(r'\((?:u32|int)\)\((a\d|[tv]\d+|-?\d+)\)', r'\1', v)
        if w != v:
            more.append(w)
    return out + more


def long_returns(code):
    """[code]: a function returning int, u32 or void* declared to return
    long long: no extsw or clrldi of the result (fn_00aa77f4)."""
    head, rest = code.split('\n', 1)
    m = re.match(r'(int|u32|void\*|u8|u16) (?=fn_)', head)
    if not m:
        return []
    out = []
    for t in ('long long', 'unsigned long long'):
        h = t + ' ' + head[m.end():]
        plain = re.sub(rf'return \({re.escape(m.group(1))}\)\(', f'return ({t})(', rest)
        bare = re.sub(r'\((?:int|u32)\)(?=\(?FIELD\(u64)', '', re.sub(rf'return \({re.escape(m.group(1))}\)\((?:\((?:int|u32)\))?', f'return ({t})(', rest))
        out += [h + '\n' + plain, h + '\n' + bare]
    return list(dict.fromkeys(out))


def pointer_results(decls, code, calls):
    """[(decls, code, calls)]: callees whose result is compared with 0
    declared to return a pointer (fn_0037a3c4 in fn_0047c728 and 4 copies):
    GCC predicts that a pointer isn't null, so the other branch moves out of
    line; a cast in the test isn't enough. All of them, then each alone."""
    from lift import callee_name
    found = []
    for key, (rtype, types, local) in calls.items():
        if rtype not in ('int', 'u32'):
            continue
        name = callee_name(key, local)
        temps = set(re.findall(rf'^ *(t\d+) = {re.escape(name)}\(', code, re.M))
        if temps and any(re.search(rf'\((?:int|u32)\)\({v}\) [!=]= \(int\)\(0\)', code) for v in temps):
            found.append((key, temps))
    out = []
    for sel in ([found] if len(found) > 1 else []) + [[f] for f in found[:6]]:
        text, new = code, dict(calls)
        for key, temps in sel:
            new[key] = ('void*', *calls[key][1:])
            for v in temps:
                text = re.sub(rf'^( *)(?:int|u32) {v};$', rf'\1void* {v};', text, flags=re.M)
                text = re.sub(rf'\((?:int|u32)\)\({v}\) ([!=]=) \(int\)\(0\)', rf'{v} \1 0', text)
        out.append((decls, text, new))
    return out


def null_returns(decls, code, calls):
    """[(decls, code, calls)]: a function that returns 0 on some paths and a
    value on another declared to return a pointer. GCC predicts `return 0` of
    a pointer type as the unlikely way (PRED_NULL_RETURN) and an int's as any
    early return, which decides where the return's block goes (fn_00453c04:
    the epilogue right after the first of four tests)."""
    from lift import callee_name
    head, rest = code.split('\n', 1)
    m = re.match(r'(int|u32) (?=fn_)', head)
    rets = re.findall(r'^ +return \((?:int|u32)\)\((.*)\);$', rest, re.M)
    if not m or not any(x in ('0', '(int)(0)') for x in rets) or all(re.fullmatch(r'(?:\(int\)\()?-?\d+\)?', x) for x in rets):
        return []
    head = 'void* ' + head[m.end():]
    out = [(list(decls), head + '\n' + re.sub(r'^( +)return \((?:int|u32)\)\(', r'\1return (void*)(', rest, flags=re.M), calls)]
    names = {callee_name(k, v[2]): k for k, v in calls.items()}
    k, new = dict(calls), out[0][1]
    for x in set(rets):
        if not re.fullmatch(r'[tv]\d+', x) or not re.search(rf'^    (?:int|u32) {x};$', new, re.M):
            continue
        sets = re.findall(rf'^ +{x} = (?:\((?:int|u32)\)\()?((?:fn|stub)_\w+)\(', new, re.M)
        if len(sets) != len(re.findall(rf'^ +{x} = ', new, re.M)) or not all(c in names and k[names[c]][0] in ('int', 'u32', 'void*') for c in sets):
            continue
        for c in sets:
            k[names[c]] = ('void*',) + tuple(k[names[c]][1:])
        new = re.sub(rf'^    (?:int|u32) {x};$', f'    void* {x};', new, flags=re.M)
        new = re.sub(rf'^( +{x} = )\((?:int|u32)\)\(', r'\1(void*)(', new, flags=re.M)
    if new != out[0][1] or k != calls:
        out.insert(0, (list(decls), new, k))
    return out


def pointer_members(decls, code):
    """[(decls, code)]: u32 members tested against 0 declared void*, since GCC
    predicts "a pointer is not null" but nothing for an integer (block order
    and which blocks are copied, fn_0047b6e0): those the function also passes
    on or reads through as pointers, all tested ones, and each alone."""
    tests = re.findall(r'\(int\)\(((?:\(&\w+\)|\w+)(?:->\w+)*(?:->|\.)(f_[0-9a-f]+))\) [!=]= \(int\)\(0\)', code)
    names = list(dict.fromkeys(f for _, f in tests))
    if not names:
        return []
    text = '\n'.join(decls)
    names = [f for f in names if re.search(rf'\b(?:u32|int) {f};', text)]
    used = [f for f in names if any(f'(void*)({x})' in code or f'+ (int)({x})' in code or f'(int)({x}) +' in code or f'FIELD({t}, {x},' in code
                                    for x, g in tests if g == f for t in ('u32', 'int', 'u8', 'u16', 'float', 'void*', 'u64'))]
    groups = ([used] if used else []) + ([names] if names != used else []) + ([[f] for f in names] if len(names) > 1 else [])
    out = []
    for g in groups:
        alt = '|'.join(g)
        nd = [re.sub(rf'\b(?:u32|int) ({alt});', r'void* \1;', d) if d.startswith('struct ') else d for d in decls]
        new = re.sub(rf'\(int\)\(((?:\(&\w+\)|\w+)(?:->\w+)*(?:->|\.)(?:{alt}))\) ([!=]=) \(int\)\(0\)', r'(\1) \2 0', code)
        out.append((nd, new))
    return out


def predicate_tests(decls, code):
    """[(decls, code)]: a comparison with something other than 0 made in an
    inline predicate (`inline bool valid() { return h != -1; }`). GCC then
    tests a bool against 0 and loses its guess that two values are rarely
    equal, so another block falls through (fn_006cee94; a bool local or a
    cast does nothing). All of them, then each alone."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not fa:
        return []
    lines = code.split('\n')
    at = []
    for i, l in enumerate(lines):
        m = re.match(r'^(.*\bif \()(.*)(\) (?:\{|\w.*;)|\))$', l)
        if m and _balanced(m.group(2)) and 'truth_' not in l and '&&' not in l and '||' not in l:
            c = re.search(r' (?:==|!=|<|>|<=|>=) (\S.*)$', m.group(2))
            if c and not re.fullmatch(r'\(*(?:\w+\)\()?0\)*', c.group(1)):
                at.append((i, f'{m.group(1)}truth_{fa.group(1)}({m.group(2)}){m.group(3)}'))
    if not at:
        return []
    d = list(decls) + [f'static inline bool truth_{fa.group(1)}(bool b) {{ return b; }}']
    out = []
    for g in ([at] if len(at) > 1 else []) + [[x] for x in at[:10]]:
        n = list(lines)
        for i, l in g:
            n[i] = l
        out.append((d, '\n'.join(n)))
    return out


def pure_facts(decls, code, calls):
    """[(decls, code, calls)]: the callees of the same file that only read
    memory in the original (tools/purity.py) declared pure, or const when
    they read none: GCC found that itself when it compiled them
    (fn_00462968: `li r0,0` before the test of a checker's result). All of
    them, then with const as pure."""
    from purity import purity
    facts = {t: purity(t) for t, (r, _, local) in calls.items() if local and local not in ('pure', 'const') and r != 'void'}
    facts = {t: f for t, f in facts.items() if f}
    if not facts:
        return []
    out = [(decls, code, {t: (*c[:2], facts[t]) if t in facts else c for t, c in calls.items()})]
    if 'const' in facts.values():
        out.append((decls, code, {t: (*c[:2], 'pure') if t in facts else c for t, c in calls.items()}))
    return out


def _common_tail(a, b):
    """(length, {name of b: name of a}) of the longest common ending of two
    statement lists whose temporaries may be named differently; a renamed
    one has to be set inside that ending."""
    names, n = {}, 0
    word = re.compile(r'\b([tv]\d+)\b')
    good = (0, {})
    while n < len(a) and n < len(b):
        x, y = a[-1 - n].strip(), b[-1 - n].strip()
        pa, pb = word.split(x), word.split(y)
        if len(pa) != len(pb):
            break
        trial = dict(names)
        if not all(u == v or re.fullmatch(r'[tv]\d+', u) and re.fullmatch(r'[tv]\d+', v) and trial.setdefault(v, u) == u
                   for u, v in zip(pa, pb)):
            break
        if any(trial.get(v, v) != v for u, v in zip(pa, pb) if u == v and re.fullmatch(r'[tv]\d+', u)):
            break
        names = trial
        n += 1
        open_ = set(k for k, v in names.items() if k != v)
        for s in b[len(b) - n:]:
            m = re.match(r' *([tv]\d+) = (.*)', s)
            used = set(word.findall(m.group(2) if m else s))
            if used & open_:
                break
            if m:
                open_.discard(m.group(1))
        else:
            if not open_ and sum(s.count('{') - s.count('}') for s in b[len(b) - n:]) == 0:
                good = (n, dict(names))
    return good


def shared_tails(decls, code):
    """[(decls, code)]: `if (c) { A; T; return x; } B; T; return x;` written
    as `if (c) { A } else { B } T; return x;`. GCC copies a short ending
    into both paths and the lift shows it twice (or more); the source has it
    once (00478104: a table allocated or set to 0, then the state set). All
    of them from the inside out, then without the last merges."""
    head, _, rest = code.partition('\n')
    lines = rest.split('\n')

    def close(i):
        depth = 0
        for j in range(i, len(lines)):
            depth += lines[j].count('{') - lines[j].count('}')
            if depth <= 0:
                return j
        return None

    states = []
    for _ in range(8):
        for i in range(len(lines) - 1, -1, -1):
            m = re.fullmatch(r'( *)if \((.*)\) \{', lines[i])
            e = close(i) if m else None
            if e is None or e == i or lines[e] != m.group(1) + '}':
                continue
            body = lines[i + 1:e]
            if not body or not re.match(r' +return\b', body[-1]):
                continue
            ind = len(m.group(1))
            k, depth = e + 1, 0
            while k < len(lines) and lines[k].strip():
                if depth == 0 and lines[k].lstrip().startswith('}'):
                    break
                depth += lines[k].count('{') - lines[k].count('}')
                k += 1
            after = lines[e + 1:k]
            if not after or not re.match(rf' {{{ind}}}return\b', after[-1]):
                continue
            n, names = _common_tail(body, after)
            if n < 2:
                continue
            a, b = body[:len(body) - n], after[:len(after) - n]
            if any(s.count('{') != s.count('}') for s in ('\n'.join(a), '\n'.join(b))):
                continue
            pad, test = m.group(1), m.group(2)
            ren = lambda s: re.sub(r'\b([tv]\d+)\b', lambda q: names.get(q.group(1), q.group(1)), s)
            tail = [pad + s[len(body[-1]) - len(body[-1].lstrip()):] for s in body[len(body) - n:]]
            if a and b:
                new = [lines[i], *a, pad + '} else {', *('    ' + s for s in b), pad + '}', *tail]
            elif a:
                new = [lines[i], *a, pad + '}', *tail]
            elif b:
                q = re.fullmatch(r'(.*) (==|!=) (\(int\)\(0\)|0)', test)
                neg = f'{q.group(1)} {"!=" if q.group(2) == "==" else "=="} {q.group(3)}' if q and _balanced(q.group(1)) else f'!({test})'
                new = [f'{pad}if ({neg}) {{', *('    ' + s for s in b), pad + '}', *tail]
            else:
                new = tail
            lines = lines[:i] + new + lines[k:]
            states.append('\n'.join([head, *lines]))
            break
        else:
            break
    out = [states[-1]] + states[-2::-1] if states else []
    return [(list(decls), c) for c in dict.fromkeys(out)]


def _negated(test):
    q = re.fullmatch(r'(.*) (==|!=) (\(int\)\(0\)|0)', test)
    if q and _balanced(q.group(1)) and '&&' not in test and '||' not in test:
        return f'{q.group(1)} {"!=" if q.group(2) == "==" else "=="} {q.group(3)}'
    return f'!({test})'


def _guards(lines):
    """`if (a) { X; if (b) { Y } } return 0; }` as `if (!a) return 0; X;
    if (!b) return 0; Y }`: the last return is gone, so Y falls off the end."""
    end = len(lines) - 1
    while end >= 0 and lines[end].strip() != '}':
        end -= 1
    r = end - 1
    m = re.fullmatch(r'    (return [^;]*;)', lines[r]) if r > 0 else None
    if not m:
        return None
    ret, body, out, pad = m.group(1), lines[:r], [], 4
    while body and body[-1] == ' ' * pad + '}':
        depth, j = 0, len(body) - 1
        while j >= 0:
            depth += body[j].count('}') - body[j].count('{')
            if depth <= 0:
                break
            j -= 1
        q = re.fullmatch(rf' {{{pad}}}if \((.*)\) \{{', body[j])
        if not q:
            break
        out += [s[pad - 4:] for s in body[:j]] + [f'    if ({_negated(q.group(1))}) {{', '        ' + ret, '    }']
        body = body[j + 1:-1]
        pad += 4
    if not out:
        return None
    return out + [s[pad - 4:] for s in body] + lines[end:]


def forgotten_returns(decls, code):
    """[(decls, code)]: a function that seems to return what its last call
    left in r3 is a `bool` one whose author forgot the `return true`
    (0045d908: `if (!heap) return false; ... memset(...); n = k; }`). The
    sign is a `return 0` elsewhere without the extsw an int gets. Also as
    u32, for the callers that hand the value on."""
    head, _, rest = code.partition('\n')
    lines = rest.split('\n')
    m = re.match(r'(extern "C" )?(int|u32|void\*|u8|bool) (fn_[0-9a-f]{8}\(.*)', head)
    if not m or not re.search(r'\breturn \((?:int|u32|void\*|u8|bool)\)\(0\);|\breturn 0;', rest):
        return []
    lines = list(lines)
    hit = False
    for i, s in enumerate(lines):                         # v2 = t2; ... return v2;
        r = re.fullmatch(r' *return (?:\(\w+\*?\))?\(?(v\d+)\)?;', s)
        if not r:
            continue
        sets = [j for j, x in enumerate(lines) if re.match(rf' *{r.group(1)} = ', x)]
        if len(sets) == 2 and all(re.search(rf'\b{r.group(1)}\b', x) is None or j in sets or j == i or re.fullmatch(rf' *\w+\*? {r.group(1)};', x)
                                  for j, x in enumerate(lines)):
            for j in sets:
                v = lines[j].split(' = ', 1)[1][:-1]
                pad = lines[j][:len(lines[j]) - len(lines[j].lstrip())]
                lines[j] = f'{pad}return {v};'
            lines[i] = ''
    for i, s in enumerate(lines):
        r = re.fullmatch(r' *return (?:\(\w+\*?\))?\(?(t\d+)\)?;', s)
        if not r or not any(re.match(rf' *{r.group(1)} = \w+\(', x) for x in lines[:i]):
            continue
        v = r.group(1)
        if sum(len(re.findall(rf'\b{v}\b', x)) for x in lines) > 3:
            continue                                      # tested or used as well
        lines[i] = ''
        hit = True
        for j, x in enumerate(lines[:i]):
            if re.match(rf' *{v} = \w+\(', x):
                lines[j] = x.replace(f'{v} = ', '', 1)
            elif re.fullmatch(rf' *\w+\*? {v};', x):
                lines[j] = ''
    if not hit:
        return []
    lines = [x for i, x in enumerate(lines) if x or i == len(lines) - 1]
    body = '\n'.join(_guards(lines) or lines)
    return [(list(decls), f'{m.group(1) or ""}{ty} {m.group(3)}\n{body}') for ty in ('bool', 'u32')]


def null_pointers(decls, code, calls):
    """[(decls, code, calls)]: every value tested against 0 a pointer, step by
    step: call results, then members too, then fields read at an offset and
    u32 variables; each also with null_returns' first version. Where a
    function guards its objects one after another, one of them typed alone
    changes nothing (004385d0, 00438a08: pointer_members and pointer_results
    together)."""
    steps, cur = [], (decls, code, calls)
    r = pointer_results(*cur)
    if r:
        cur = r[0]
        steps.append(cur)
    m = pointer_members(cur[0], cur[1])
    if m:
        both = [(d, c, cur[2]) for d, c in m[:2]]
        steps += both
        cur = both[-1]
    text = re.sub(r'\(int\)\(FIELD\(u32, ([^\n]*?), (\w+)\)\) ([!=]=) \(int\)\(0\)', r'FIELD(void*, \1, \2) \3 0', cur[1])
    for v in set(re.findall(r'^ +u32 (v\d+);$', text, re.M)):
        if re.search(rf'\(int\)\({v}\) [!=]= \(int\)\(0\)', text):
            text = re.sub(rf'^( +)u32 {v};$', rf'\1void* {v};', text, flags=re.M)
            text = re.sub(rf'^( +){v} = \(u32\)\(', rf'\1{v} = (void*)(', text, flags=re.M)
            text = re.sub(rf'\(int\)\({v}\) ([!=]=) \(int\)\(0\)', rf'{v} \1 0', text)
    if text != cur[1]:
        steps.append((cur[0], text, cur[2]))
    out = list(steps)
    for s in steps[-2:]:
        out += [x if len(x) == 3 else (*x, s[2]) for x in null_returns(*s)[:1]]
    return out


def inplace_ifs(code):
    """[code]: `if (c) b = f(a); else b = a;` as `if (c) a = f(a);` with one
    variable throughout (fn_003e38f8: v *= 0.5f). All of them, then each."""
    pat = re.compile(r'^( +)if \((.*)\) \{\n((?:\1    .*\n)*?)\1    (v\d+) = (.*);\n\1\} else \{\n\1    \4 = \((\w+\*?)\)\((v\d+)\);\n\1\}\n'
                     r'|^( +)if \((.*)\) \{\n\8    (v\d+) = \((\w+\*?)\)\((v\d+)\);\n\8\} else \{\n((?:\8    .*\n)*?)\8    \10 = (.*);\n\8\}\n', re.M)
    def one(text, m):
        if m.group(1) is not None:
            pad, cond, body, b, ex, a = m.group(1, 2, 3, 4, 5, 7)
            new = f'{pad}if ({cond}) {{\n{body}{pad}    {a} = {ex};\n{pad}}}\n'
        else:
            pad, cond, b, a, body, ex = m.group(8, 9, 10, 12, 13, 14)
            flip = re.sub(r' (==|!=) (?=\(int\)\(0\)$)', lambda q: ' != ' if q.group(1) == '==' else ' == ', cond)
            cond = flip if flip != cond else f'!({cond})'
            new = f'{pad}if ({cond}) {{\n{body}{pad}    {a} = {ex};\n{pad}}}\n'
        ty = {v: t for t, v in re.findall(r'^    (\w+\*?) (v\d+);$', text, re.M)}
        if a == b or ty.get(a) != ty.get(b) or len(re.findall(rf'^ +{b} = ', text, re.M)) != 2:
            return None
        tail = text[m.end():]
        if re.search(rf'\b{a}\b', tail):
            return None
        out = text[:m.start()] + new + re.sub(rf'\b{b}\b', a, tail)
        return re.sub(rf'^    \w+\*? {b};\n', '', out, count=1, flags=re.M)
    out, text, at = [], code, 0
    while True:
        m = pat.search(text, at)
        if not m:
            break
        new = one(text, m)
        if new is None:
            at = m.end()
        else:
            text, at = new, m.start()
    if text != code:
        out.append(text)
    for m in pat.finditer(code):
        new = one(code, m)
        if new and new not in out:
            out.append(new)
    return out


def short_returns(code):
    """[code]: a function whose every return is (int)(short)(x), or a
    (u16)/(u8) of one, declared to return that type: a converted float's
    halfword is then loaded with lhz (fn_003e38f8)."""
    head, rest = code.split('\n', 1)
    m = re.match(r'(int|u32|u16|u8) (?=fn_)', head)
    rets = re.findall(r'^ +return (.*);$', rest, re.M)
    if not m or not rets:
        return []
    out = []
    for ty, pat in (('short', r'^( +return )\((?:int|u32)\)\((?:\(int\))?\(short\)\((.*)\)\);$'), ('signed char', r'^( +return )\((?:int|u32)\)\((?:\(int\))?\(signed char\)\((.*)\)\);$'),
                    ('u16', r'^( +return )\((?:int|u32)\)\(\(u16\)\((.*)\)\);$'), ('u8', r'^( +return )\((?:int|u32)\)\(\(u8\)\((.*)\)\);$')):
        n = 0
        def sub(q):
            nonlocal n
            n += 1
            return f'{q.group(1)}({ty})({q.group(2)});'
        new = re.sub(pat, sub, rest, flags=re.M)
        if n:
            new = re.sub(r'^( +return )\((?:int|u32)\)\(', rf'\1({ty})(', new, flags=re.M)
            out.append(f'{ty} {head[m.end():]}\n{new}')
    return out


def guard_reads(code):
    """[code]: a member read inside an `if` for its first call or statement
    read into a local before the `if` (fn_0099fcec: q = g.f_c; if (g.f_0)
    f(q + 8, g.f_0)): one read alone, all of them, and with the condition's
    own members too."""
    lines = code.split('\n')
    member = re.compile(r'(?<![\w&>.])(?:\(&g_\w+\)|[av]\d+)(?:->f_[0-9a-f]+)+(?![\w(\[]|->|\.)')
    out = []
    n = int(_fresh(code)[1:-1])
    for i, x in enumerate(lines):
        m = re.match(r'^( +)if \((.*)\) \{$', x)
        if not m or i + 1 >= len(lines):
            continue
        pad = m.group(1)
        j = i + 1                                            # the plain statements up to the first call or store
        while j < len(lines) and re.match(rf'^{pad}    \S.*;$', lines[j]) and j < i + 6:
            j += 1
            if re.search(r'\w\(', re.sub(r'\((?:int|u32|u8|u16|void\*|char\*|float|short|signed char)\)\(', '', lines[j - 1])) or '->' in lines[j - 1].split(' = ')[0]:
                break
        if j == i + 1:
            continue
        block = '\n'.join(lines[i + 1:j])
        reads = [r for r in dict.fromkeys(member.findall(block.split(' = ', 1)[-1] if block.count('\n') == 0 and '->' in block.split(' = ')[0] else block))]
        inside = [r for r in reads if r not in m.group(2)]
        for g in ([[r] for r in inside[:4]] if len(inside) != 1 else []) + ([inside[:4]] if inside else []) + ([reads[:4]] if reads != inside else []):
            head, new = [], block
            for k, r in enumerate(g):
                head.append(f'{pad}__typeof__({r}) c{n + k}_ = {r};')
                new = re.sub(re.escape(r) + r'(?![\w(\[]|->|\.)', f'c{n + k}_', new)
            cond = x
            if g == reads[:4]:
                for k, r in enumerate(g):
                    cond = re.sub(re.escape(r) + r'(?![\w(\[]|->|\.)', f'c{n + k}_', cond)
            if re.match(r'^ *\} else', x):
                continue
            out.append('\n'.join(lines[:i] + head + [cond] + new.split('\n') + lines[j:]))
    return list(dict.fromkeys(out))[:16]


def split_unions(decls, code):
    """[(decls, code)]: a union member of the local l (a slot written as
    bits and read as a float) as a variable of its own, a one-member struct
    left as that member: GCC compares a separate union's float the other
    way round (fn_00a77af0)."""
    k = next((i for i, d in enumerate(decls) if re.match(r'struct unk_\w+_l \{', d)), None)
    if k is None or '(&l)' in code and False:
        return []
    decl = decls[k]
    moved = []

    def out_of(m):
        moved.append((m.group(1), m.group(2)))
        return ''
    decl2 = re.sub(r'\n? *(union \{[^{}]*\}) (f_[0-9a-f]+);', out_of, decl)
    if not moved:
        return []
    body, lines = code, []
    for u, f in moved:
        body = re.sub(rf'\bl\.{f}\b', f'u{f[1:]}', body)
        lines.append(f'    {u} u{f[1:]};')
    decl2 = re.sub(r'\n? *char pad_[0-9a-f]+\[\d+\];(?=\s*\};)', '', decl2)
    out = []
    ml = re.search(r'^    unk_\w+_l l;$', body, re.M)
    if not ml:
        return []
    for block in ('\n'.join([ml.group(0)] + lines), '\n'.join(lines + [ml.group(0)])):
        out.append((decls[:k] + [decl2] + decls[k + 1:], body.replace(ml.group(0), block, 1)))
    one_m = re.fullmatch(r'struct unk_\w+_l \{\s*(\w+) f_0;\s*\};', decl2)
    if one_m:
        b2 = re.sub(r'\(&l\)', '(&l)', re.sub(r'\bl\.f_0\b', 'l', body))
        out = [(decls[:k] + decls[k + 1:], b2.replace(ml.group(0), '\n'.join([f'    {one_m.group(1)} l;'] + lines), 1))] + out
    return out


def zero_args(decls, code):
    """[(decls, code)]: a constant float argument that is really the value
    the caller preloads to return (f1 = 0.0f before the last test), dropped
    from the calls (fn_00424274). The callee's prototype follows."""
    pat = re.compile(r'\b((?:stub|fn)_[0-9a-f]{8})(_\d)?\(((?:[^()\n]|\([^()\n]*\)|\((?:[^()\n]|\([^()\n]*\))*\))*?)(?:, )?\(float\)\(-?[0-9.]+f\)\)')
    ms = [m for m in pat.finditer(code)]
    if not code.startswith('float '):
        return []
    c2 = pat.sub(lambda m: f'{m.group(1)}({m.group(3)})', code)
    d2 = list(decls)
    for vf in re.findall(r'->(vf\d+)\(\(float\)\(-?[0-9.]+f\)\)', c2):       # a virtual call's only argument
        c2 = re.sub(rf'->{vf}\(\(float\)\(-?[0-9.]+f\)\)', f'->{vf}()', c2)
        d2 = [re.sub(rf'\b{vf}\(float\)', f'{vf}()', d) for d in d2]
    for m in ms:
        name = m.group(1) + (m.group(2) or '')
        d2 = [re.sub(r'(?:, )?float\)', ')', d) if re.search(rf'\b{name}\(', d) else d for d in d2]
        if m.group(2) and any(re.search(rf'\b{m.group(1)}\(', d) for d in d2):
            d2 = [d for d in d2 if not re.search(rf'\b{name}\(', d)]
        else:
            d2 = [re.sub(rf'\b{name}\(', m.group(1) + '(', d) for d in d2]
    return [(d2, c2)] if c2 != code else []


def range_tests(code):
    """[code]: an unsigned range test of a narrow value, (E + -3 & 0xff) <= 2,
    as the two comparisons the original wrote on a named value, k >= 3 &&
    k <= 5 (fn_0042438c, a 4-bit kind). Also without the narrowing, and the
    negated tests."""
    out = []
    pat = re.compile(r'^( *)(if \(|\} else if \()', re.M)
    for m in re.finditer(r' \+ -(\d+)\)(?: & (0xff|0xffff)\))? (<=|>) \(u32\)\((\d+)\)', code):
        # the operand E: back to the parenthesis that opens the sum
        a, depth = m.start(), 0
        while a > 0:
            ch = code[a - 1]
            if ch in ')]':
                depth += 1
            elif ch in '([':
                if depth == 0:
                    break
                depth -= 1
            elif ch == '\n':
                break
            a -= 1
        e = code[a:m.start()]
        # the casts and parentheses around it
        b, end = a - 1, m.end()
        need = 1 if m.group(2) else 0
        while True:
            q = re.search(r'\((?:u32|int|u8|u16)\)$', code[:b])
            if q:
                b = q.start()
            elif need and code[b - 1:b] == '(':
                b -= 1
                need -= 1
            else:
                break
        lo, hi = int(m.group(1)), int(m.group(1)) + int(m.group(4))
        if need or lo > hi or not e.strip():
            continue
        test = (lambda k: f'{k} >= {lo} && {k} <= {hi}') if m.group(3) == '<=' else (lambda k: f'{k} < {lo} || {k} > {hi}')
        if code[b:end].count('(') != code[b:end].count(')'):
            continue
        out.append(code[:b] + '(' + test(f'(int)({e})') + ')' + code[end:])
        ls = code.rfind('\n', 0, b) + 1
        mi = re.match(r'( *)if \(', code[ls:])
        if mi:
            name = 'c' + _fresh(code)[1:]
            for t in ('u8', 'int', 'u32'):
                out.append(code[:ls] + f'{mi.group(1)}{t} {name} = ({t})({e});\n' + code[ls:b] + '(' + test(name) + ')' + code[end:])
    return out[:24]


def one_class(decls, code):
    """[(decls, code)]: the lifter gives a virtual slot called with other
    argument types a second class for the same object, ((unk_X_vs0*)(a0))->
    vf140(1, 0, ..) beside a0->vf140(1, (u16)..): the original has one class
    (fn_0038d748). The calls go to the object's own class, or to the first
    such class, with either signature."""
    casts = list(dict.fromkeys(re.findall(r'\(\((unk_\w+?_v[a-z]*\d+)\*\)\((\w+)\)\)->(vf\d+)\(', code)))
    if not casts:
        return []
    out = []
    sig = lambda cls, vf: next((m.group(0) for d in decls if d.startswith(f'struct {cls} {{')
                                for m in [re.search(rf'^    virtual (?:[\w ]+\*?) {vf}\(.*?\);$', d, re.M)] if m), None)
    d2, c2, other, changed = list(decls), code, [], False
    first = {}
    for cls, var, vf in casts:
        mt = re.search(rf'\b(unk_\w+)\* {var}\b(?!_)', code)
        own = mt.group(1) if mt and sig(mt.group(1), vf) else first.setdefault((var, vf), cls)
        if own == cls:
            continue
        c2 = c2.replace(f'(({cls}*)({var}))->{vf}(', f'{var}->{vf}(' if mt and own == mt.group(1) else f'(({own}*)({var}))->{vf}(')
        changed = True
        if sig(own, vf) != sig(cls, vf):
            other.append((own, sig(own, vf), sig(cls, vf)))
    if not changed:
        return []
    d2 = [d for d in d2 if not (m := re.match(r'struct (\w+) \{', d)) or m.group(1) not in {c for c, _, _ in casts} or m.group(1) in c2]
    out.append((d2, c2))
    if other:
        d3 = list(d2)
        for own, a, b in other:
            if a and b:
                d3 = [d.replace(a, b) if d.startswith(f'struct {own} {{') else d for d in d3]
        out.append((d3, c2))
    return out


_LATCH_EXIT = re.compile(r'^( *)if \((.*)\) \{$')


def _uncast(t):
    return re.sub(r'\((?:int|u32|char\*|void\*)\)', '', t)


def shared_latches(code):
    """[code]: a loop whose closing test the compiler's paths share, lifted
    as `for (;;)` with the test and the increments copied at the end of each
    path, with one test at its end again (fn_00626cc4: 545 to 88): the inner
    copies go, their paths fall through to the last. As do ... while, and as
    a for with < or != and its counter named; a bdnz count (--v == 0) as a
    counter from 0. A path that isn't followed by the end of the loop gets
    another meaning: the comparison with the original sorts that out."""
    lines = code.split('\n')
    out = []
    for i, x in enumerate(lines):
        m = re.match(r'^( *)for \(;;\) \{$', x)
        if not m:
            continue
        pad = m.group(1)
        end = next((j for j in range(i + 1, len(lines)) if lines[j] == pad + '}'), None)
        if end is None:
            continue
        body = lines[i + 1:end]
        # the exits: if (C) { assignments; break; }
        exits = []
        for j, y in enumerate(body):
            mi = _LATCH_EXIT.match(y)
            if not mi:
                continue
            k = j + 1
            while k < len(body) and re.match(rf'^{mi.group(1)}    v\d+ = .*;$', body[k]):
                k += 1
            if k + 1 < len(body) and body[k] == mi.group(1) + '    break;' and body[k + 1] == mi.group(1) + '}':
                exits.append((re.sub(r'[()]', '', _uncast(mi.group(2))), j, k + 2, mi.group(2)))
        count = {}
        for c, *_ in exits:
            count[c] = count.get(c, 0) + 1
        if not count:
            continue
        cond = max(count, key=count.get)
        if count[cond] < 2:
            continue
        # the increments after the last test
        t = len(body)
        while t and re.match(rf'^{pad}    v\d+ = .*;$', body[t - 1]):
            t -= 1
        tail = body[t:]
        incs, moves_ = [], []
        for y in tail:
            mv = re.match(r'^ *(v\d+) = (\(.*\));$', y)
            u = _uncast(mv.group(2)).strip('()')
            q = re.fullmatch(rf'{mv.group(1)} ([+-]) (-?\w+)', u)
            (incs if q else moves_).append((y, mv.group(1), q and q.group(2) if not q or q.group(1) == '+' else '-' + q.group(2)))
        # a next value computed on each path, v20 = v13 + 1; ... v13 = v20
        kept_moves = []
        for y, v, _ in moves_:
            src = _uncast(y.split(' = ', 1)[1]).strip('();')
            sets = [b for b in body[:t] if b is not None and re.match(rf'^ *{src} = ', b)] if re.fullmatch(r'v\d+', src) else []
            vals = {_uncast(b.split(' = ', 1)[1]).strip('();') for b in sets}
            q = re.fullmatch(rf'{v} \+ (-?\d+)', next(iter(vals))) if len(vals) == 1 else None
            if q:
                incs.append((f'{pad}    {v} = {v} + {q.group(1)};', v, q.group(1)))
                body = [None if b in sets else b for b in body]
            else:
                kept_moves.append(y)
        # drop the exits
        gone = set()
        for c, a, b, _ in exits:
            if c == cond:
                gone |= set(range(a, b))
        rest = [y for j, y in enumerate(body[:t]) if j not in gone and y is not None]
        text = '\n'.join(rest)
        for _ in range(3):
            text = re.sub(r'\n( *)\} else \{\n\1\}(?=\n|$)', r'\n\1}', text)
        body2 = text.split('\n') if text else []
        # the closing test after the increments
        full = next(f for c, _, _, f in exits if c == cond)
        down = re.fullmatch(r'--(v\d+) == 0', cond)
        pre, count_decl = lines[:i], None
        tests = []
        if down:
            n = down.group(1)
            tests.append((f'--{n} != 0', None))
        else:
            c2 = _uncast(full)
            ok = False
            for _, v, k in incs:
                if re.search(rf'\b{v} \+ {re.escape(str(k))}(?!\w)', c2):
                    c2 = re.sub(rf'\(?\b{v} \+ {re.escape(str(k))}(?!\w)\)?', lambda m0: f'(int){v}' if m0.group(0).count('(') == m0.group(0).count(')') else m0.group(0).replace(f'{v} + {k}', f'(int){v}'), c2)
                    ok = True
                else:
                    qc = re.search(rf'\(*\b{v}\)* == \(*(-?\d+)\)*$', c2)
                    if qc and re.fullmatch(r'-?\d+', str(k)):
                        c2 = f'(int){v} == {int(qc.group(1)) + int(k)}'
                        ok = True
            if not ok or c2.count(' == ') != 1 or c2.count('(') != c2.count(')'):
                continue
            a, b = c2.split(' == ')
            if a.count('(') != a.count(')'):
                continue
            tests.append((f'{a} != {b}', (a, b)))
        incl = [y for y, _, _ in incs]
        base = pre + [pad + 'do {'] + body2 + kept_moves
        for test, ab in tests:
            out.append('\n'.join(base + incl + [f'{pad}}} while ({test});'] + lines[end + 1:]))
        if down:
            n = down.group(1)
            at = next((j for j in range(i - 1, 0, -1) if re.match(rf'^ *{n} = ', lines[j])), None)
            if at is not None:
                limit = lines[at].split(' = ', 1)[1].rstrip(';')
                name = 'n' + _fresh(code)[1:]
                p2 = pre[:at] + pre[at + 1:]
                iv = [f'{v} = {v} + {k}' for _, v, k in incs]
                for step in dict.fromkeys((', '.join([name + '++'] + iv), name + '++')):
                    extra = [] if step != name + '++' else incl
                    out.append('\n'.join(p2 + [f'{pad}for (int {name} = 0; {name} < (int){limit}; {step}) {{'] + body2 + kept_moves + extra + lines[end:]))
        else:
            a, b = tests[0][1]
            # the counter: the incremented variable in the test
            cv = next((v for _, v, _ in incs if re.search(rf'\b{v}\b', a + ' ' + b)), None)
            if cv:
                other = b if re.search(rf'\b{cv}\b', a) else a
                me = a if other is b else b
                casts = re.match(r'(?:\(int\)|\()*', me)
                iv = [f'{v} = {v} + {k}' for _, v, k in incs]
                own = [f'{v} = {v} + {k}' for _, v, k in incs if v == cv]
                for op in ('<', '!='):
                    out.append('\n'.join(pre + [f'{pad}for (; (int)({me}) {op} (int)({other}); {", ".join(iv)}) {{'] + body2 + kept_moves + lines[end:]))
                    if len(iv) > 1:
                        out.append('\n'.join(pre + [f'{pad}for (; (int)({me}) {op} (int)({other}); {own[0]}) {{'] + body2 + kept_moves
                                             + [y for y, v, _ in incs if v != cv] + lines[end:]))
    # void* and typed variables stepped by an addition: through int
    return [re.sub(r'\b(v\d+) = \1 \+ (-?\d+)', lambda m1: f'{m1.group(1)} = (__typeof__({m1.group(1)}))((int){m1.group(1)} + {m1.group(2)})', c) for c in dict.fromkeys(out)]


def word_params(code):
    """[code]: a void* parameter that is only compared with 0 and passed on
    taken as a u32 (GCC expects a pointer not to be null and lays the
    blocks out for that; fn_0043c2bc's a3): one at a time, all together."""
    head, _, body = code.partition('\n')
    names = [n for n in re.findall(r'\bvoid\* (a\d+)\b', head)
             if re.search(rf'\(int\)\({n}\) [!=]= ', body) and not re.search(rf'\(char\*\){n}\b|FIELD\([^,]*, {n},', body)]
    out = []
    for g in [[n] for n in names] + ([names] if len(names) > 1 else []):
        for t in ('u32', 'int'):
            h = head
            for n in g:
                h = re.sub(rf'\bvoid\* {n}\b', f'{t} {n}', h)
            out.append(h + '\n' + body)
    return out


def swap_returns(code):
    """[code]: `if (C) { A; return; } B` with the two parts exchanged,
    `if (!C) { B; return; } A` (fn_0038e974): GCC puts the first one first."""
    lines = code.split('\n')
    out = []
    for i, x in enumerate(lines):
        m = re.match(r'^( +)if \((.*)\) \{$', x)
        if not m:
            continue
        pad = m.group(1)
        j = next((j for j in range(i + 1, len(lines)) if lines[j].startswith(pad + '}')), None)
        if j is None or lines[j] != pad + '}' or not re.match(rf'^{pad}    return\b', lines[j - 1]):
            continue
        k = next((k for k in range(j + 1, len(lines)) if lines[k] == pad[4:] + '}'), None)
        if k is None or k == j + 1:
            continue
        rest = lines[j + 1:k]
        if not re.match(rf'^{pad}return\b', rest[-1]):
            if len(pad) > 4 or not code.startswith('void '):
                continue
            rest = rest + [pad + 'return;']
        c = m.group(2)
        q = re.fullmatch(r'(\(\w+\*?\)\([^&|]*\)) (==|!=) (\(\w+\*?\)\([^&|]*\))', c)
        neg = f'{q.group(1)} {"!=" if q.group(2) == "==" else "=="} {q.group(3)}' if q else f'!({c})'
        out.append('\n'.join(lines[:i] + [f'{pad}if ({neg}) {{'] + ['    ' + y for y in rest] + [pad + '}']
                             + [y[4:] for y in lines[i + 1:j]] + lines[k:]))
    return out[:12]


def products(code):
    """[code]: a pair of shifts the lifter copied from the machine code,
    (x << 4) - (x << 2), as the product it came from, x * 12 (fn_0047646c:
    the shifts are then scheduled apart as in the original). All of them
    signed or unsigned; one expression alone; the product in a variable
    when it is used twice."""
    at, i = [], 0
    pat = re.compile(r'\((?:int|u32)\)\(')
    head = re.compile(r'(?:\((?:int|u32)\))?\(\(u32\)\(')
    while True:
        m = head.search(code, i)
        if not m:
            break
        i = m.start() + 1
        j = _close(code, m.end() - 1)
        if not j:
            continue
        x = code[m.end():j - 1]
        q = re.match(r' << (\d+)\) ([-+]) ', code[j:])
        if q:                                                # (x << A) -+ (x << B), or + x
            k = j + q.end()
            r = re.match(r'(?:\((?:int|u32)\))?\(\(u32\)\(' + re.escape(x) + r'\) << (\d+)\)', code[k:])
            if r:
                a, b = int(q.group(1)), int(r.group(1))
                n = 2 ** a - 2 ** b if q.group(2) == '-' else 2 ** a + 2 ** b
                at.append((m.start(), k + r.end(), x, n))
                continue
            r = re.match(r'(?:\((?:int|u32)\))?\(' + re.escape(x) + r'\)', code[k:])
            if r:
                a = int(q.group(1))
                at.append((m.start(), k + r.end(), x, 2 ** a + (1 if q.group(2) == '+' else -1)))
    at = [t for n, t in enumerate(at) if not any(o is not t and o[0] <= t[0] and t[1] <= o[1] for o in at)]
    if not at:
        return []
    out = []

    def put(which, t):
        c = code
        for s, e, x, n in sorted(which, reverse=True):
            c = c[:s] + f'(int)(({t})({x}) * {n})' + c[e:]
        return c
    for t in ('int', 'u32'):
        out.append(put(at, t))
        if len(at) > 1:
            for one in at[:4]:
                out.append(put([one], t))
    texts = {}
    for s, e, x, n in at:
        texts.setdefault(code[s:e], []).append((s, e, x, n))
    for text, uses in texts.items():
        if len(uses) < 2:
            continue
        ls = code.rfind('\n', 0, uses[0][0]) + 1
        pad = re.match(r' *', code[ls:]).group(0)
        name = 'c' + _fresh(code)[1:]
        _, _, x, n = uses[0]
        out.append(code[:ls] + f'{pad}int {name} = (int)({x}) * {n};\n' + code[ls:].replace(text, name))
    return list(dict.fromkeys(out))


def _index_of(t):
    """(X, K) for an index text scaled by K: (int)((u32)(X) << 3), (int)(X) * 12,
    (int)((X) * 12), (int)(((u32)(X) << 4) - ((u32)(X) << 2)); else None."""
    t = t.strip()
    while True:
        m = re.match(r'\((?:int|u32)\)(?=\()', t)
        if m and _close(t, m.end()) == len(t):
            t = t[m.end():]
        elif t.startswith('(') and not re.match(r'\((?:int|u32|u8|u16|short|void\*|char\*|signed char)\)', t) and _close(t, 0) == len(t):
            t = t[1:-1].strip()
        else:
            break
    m = re.match(r'^(.*) \* (\d+)$', t)
    if m and _balanced(m.group(1)):
        return m.group(1), int(m.group(2))
    m = re.match(r'^(.*) << (\d+)$', t)
    if m and _balanced(m.group(1)):
        return m.group(1), 1 << int(m.group(2))
    for op in (' - ', ' + '):
        i = t.find(op)
        while i > 0:
            if _balanced(t[:i]):
                a, b = _index_of(t[:i]), _index_of(t[i + 3:])
                if a and b and _plain(a[0]) == _plain(b[0]):
                    return a[0], a[1] - b[1] if op == ' - ' else a[1] + b[1]
                if a and op == ' + ' and _plain(a[0]) == _plain(t[i + 3:]):
                    return a[0], a[1] + 1
                if a and op == ' - ' and _plain(a[0]) == _plain(t[i + 3:]):
                    return a[0], a[1] - 1
            i = t.find(op, i + 1)
    return None


def _balanced(t):
    d = 0
    for ch in t:
        d += (ch == '(') - (ch == ')')
        if d < 0:
            return False
    return d == 0


def _plain(t):
    return re.sub(r'\((?:int|u32)\)|[()\s]', '', t)


_REC_SIZE = {'u8': 1, 'signed char': 1, 'char': 1, 'u16': 2, 'short': 2, 'u32': 4, 'int': 4, 'float': 4, 'void*': 4, 'u64': 8, 'double': 8, 'long long': 8}


def record_params(decls, code):
    """[(decls, code)]: FIELD(T, (char*)a1 + (int)(x * 48), D) as a1[x].f_D
    with a1 itself declared a pointer to a 48-byte record: only a typed
    parameter, local or member puts the base first in the address sum, a
    cast void* doesn't (fn_002d4bc4: add r11,r4,r11). One base at a time,
    then all of them."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not fa:
        return []
    given, code = code, _bases_first(code)
    base = r'(?:\((?:char\*|int|u32|void\*)\))+(?:(\w+(?:->f_[0-9a-f]+)*)|\((\w+(?:->f_[0-9a-f]+)*)\))'
    found = {}
    for m in re.finditer(r'FIELD\(([\w ]+\*?), ' + base + r' \+ ', code):
        end = _close(code, m.start() + 5)
        if not end:
            continue
        inner = code[m.end():end - 1]
        q = re.match(r'^(.*), (\d+)$', inner, re.S)
        if not q or '\n' in inner:
            continue
        ix = _index_of(q.group(1))
        name = m.group(2) or m.group(3)
        if ix and m.group(1) in _REC_SIZE:
            found.setdefault(name, []).append((m.start(), end, m.group(1), ix[0], ix[1], int(q.group(2)), 'v'))
    for m in re.finditer(r'\(void\*\)\((?=\((?:char\*|int)\))' + base + r' \+ ', code):
        end = _close(code, m.start() + 7)
        if not end:
            continue
        ix = _index_of(code[m.end():end - 1]) if '\n' not in code[m.end():end] else None
        name = m.group(1) or m.group(2)
        if ix:
            found.setdefault(name, []).append((m.start(), end, None, ix[0], ix[1], 0, 'a'))
    good = {}
    for name, uses in found.items():
        ks = {u[4] for u in uses}
        if len(ks) != 1 or not any(u[2] for u in uses) and ks != {0} and '->' in name:
            continue
        k = ks.pop()
        if k < 1 or any(u[5] + _REC_SIZE.get(u[2], 0) > k for u in uses):
            continue
        members = {}
        for u in uses:
            if u[2]:
                members.setdefault(u[5], u[2])
        if any(_REC_SIZE[members[u[5]]] != _REC_SIZE[u[2]] for u in uses if u[2]):
            continue
        good[name] = (k, members, uses)
    if not good:
        return []

    def build(names, accessor=False):
        d2, c2, edits = list(decls), code, []
        types = {}
        for n, name in enumerate(names):
            k, members, uses = good[name]
            tag = f'rec_{fa.group(1)}_{n}'
            if set(members) == {0} and _REC_SIZE[members[0]] == k:
                types[name] = (members[0], True, members)
            else:
                pos, f = 0, []
                for o in sorted(members):
                    if o < pos:
                        return None
                    if o > pos:
                        f.append(f'char p{pos}[{o - pos}];')
                    f.append(f'{members[o]} f_{o:x};')
                    pos = o + _REC_SIZE[members[o]]
                if pos < k:
                    f.append(f'char p{pos}[{k - pos}];')
                d2.insert(0, f'struct {tag} {{ {" ".join(f)} }};')
                types[name] = (tag, False, members)
            for s0, e0, t, x, _, o, kind in uses:
                ty, scalar, mem = types[name]
                if accessor:
                    at = f'at_{fa.group(1)}_{names.index(name)}((u32)({name}), {x})'
                    if kind == 'a':
                        edits.append((s0, e0, f'(void*)({at})'))
                    else:
                        ref = f'(*{at})' if scalar else f'{at}->f_{o:x}'
                        store = code[e0:e0 + 3] == ' = '
                        edits.append((s0, e0, ref if t == mem[o] or store else f'(*({t}*)&{ref})'))
                    continue
                if kind == 'a':
                    edits.append((s0, e0, f'(void*)(&{name}[{x}])'))
                else:
                    ref = f'{name}[{x}]' + ('' if scalar else f'.f_{o:x}')
                    store = code[e0:e0 + 3] == ' = '
                    edits.append((s0, e0, ref if t == mem[o] or store else f'(*({t}*)&{ref})'))
        edits.sort(reverse=True)
        last = len(code) + 1
        for s0, e0, new in edits:
            if e0 > last:
                return None                                  # one access inside another
            c2 = c2[:s0] + new + c2[e0:]
            last = s0
        if accessor:
            at = 0
            while at < len(d2) and d2[at].startswith(f'struct rec_{fa.group(1)}_'):
                at += 1
            for n, name in enumerate(names):
                ty = types[name][0]
                d2.insert(at, f'static inline {ty}* at_{fa.group(1)}_{n}(u32 r, int i) {{ return ({ty}*)r + i; }}')
            return d2, c2
        head, _, body = c2.partition('\n')
        for name in names:
            ty = types[name][0]
            if '->' not in name:
                h2 = re.sub(rf'\b(?:void\*|int|u32|\w+\*) {name}\b(?=[,)])', f'{ty}* {name}', head)
                if h2 != head:
                    n = [q.split()[-1].lstrip('*') for q in head[head.index('(') + 1:head.rindex(')')].split(',')].index(name)
                    head = h2
                    i = 0
                    while (i := body.find(f'fn_{fa.group(1)}(', i)) >= 0:      # calls itself
                        i = body.index('(', i)
                        j = _close(body, i)
                        args = _split_args(body[i + 1:j - 1])
                        if n < len(args):
                            args[n] = re.sub(r'^ *\(\w+\*?\)', f'({ty}*)', args[n])
                            body = body[:i + 1] + ', '.join(q.strip() for q in args) + body[j - 1:]
                else:
                    b2 = re.sub(rf'^(    )(?:void\*|int|u32) {name};$', rf'\1{ty}* {name};', body, flags=re.M)
                    if b2 == body:                            # __typeof__(a0->f_0) c0_ = a0->f_0: the member's type
                        mt = re.search(rf'^ *__typeof__\((?:\w+->)*\w+->(f_[0-9a-f]+)\) {name} = ', body, re.M)
                        hits = [i for i, d in enumerate(d2) if mt and re.search(rf'^\s*(?:u32|int|void\*|{ty}\*) {mt.group(1)};', d, re.M)]
                        if len(hits) != 1:
                            return None
                        d2[hits[0]] = re.sub(rf'\b(?:u32 |int |void\* )(?={mt.group(1)};)', f'{ty}* ', d2[hits[0]])
                    body = re.sub(rf'(?<![\w>.]){name} = \((?:void\*|int|u32)\)\(', f'{name} = ({ty}*)(', b2)
                    for src in set(re.findall(rf'(?<![\w>.]){name} = \({ty}\*\)\([^;\n]*->(f_[0-9a-f]+)\);', body)):
                        hits = [i for i, d in enumerate(d2) if re.search(rf'^\s*(?:u32|int|void\*) {src};', d, re.M)]
                        if len(hits) == 1:                    # the member it comes from
                            d2[hits[0]] = re.sub(rf'\b(?:u32 |int |void\* )(?={src};)', f'{ty}* ', d2[hits[0]])
                            body = re.sub(rf'(->{src}) = \((?:void\*|int|u32)\)\(', rf'\1 = ({ty}*)(', body)
            else:
                owner, field = name.rsplit('->', 1)
                hits = [i for i, d in enumerate(d2) if re.search(rf'^\s*(?:u32|int|void\*) {field};', d, re.M) or re.search(rf' (?:u32|int|void\*) {field};', d)]
                if len(hits) != 1:
                    return None
                d2[hits[0]] = re.sub(rf'\b(?:u32 |int |void\* )(?={field};)', f'{ty}* ', d2[hits[0]])
                if not types[name][1]:                        # the record before its user
                    pass
                body = re.sub(rf'(->{field}) = \((?:void\*|int|u32)\)\(', rf'\1 = ({ty}*)(', body)
        return d2, head + '\n' + body
    out = []
    names = list(good)
    for g in [[n] for n in names[:5]] + ([names] if len(names) > 1 else []):
        for accessor in (False, True):
            r = build(g, accessor)
            if r and r[1] != given:
                out.append(r)
    return out


def _bases_first(code):
    """FIELD(T, INDEX + BASE, D) with the base (a name or a member) first."""
    out, i = [], 0
    simple = re.compile(r'(?:\((?:char\*|int|u32|void\*)\))+\(?\w+(?:->f_[0-9a-f]+)*\)?$')
    while (m := re.compile(r'FIELD\([\w ]+\*?, ').search(code, i)):
        end = _close(code, m.start() + 5)
        out.append(code[i:m.end()])
        i = m.end()
        if not end:
            continue
        inner = code[i:end - 1]
        q = re.match(r'^(.*), (\d+)$', inner)
        if not q:
            continue
        x = q.group(1)
        while (w := re.match(r'^(?:\((?:void\*|u32|int)\))?\((.*)\)$', x)) and _balanced(w.group(1)):
            x = w.group(1)
        depth, cut = 0, None
        for k, c in enumerate(x):
            depth += (c == '(') - (c == ')')
            if depth == 0 and x.startswith(' + ', k):
                cut = k
        if cut is None:
            continue
        a, b = x[:cut], x[cut + 3:]
        while (w := re.match(r'^\(char\*\)\(\((?:u32|int|void\*)\)\((.*)\)\)$', a)) and _balanced(w.group(1)):
            a = f'(char*)({w.group(1)})'
        if simple.match(b) and not simple.match(a):
            a, b = b, a
        out.append(f'{a} + {b}, {q.group(2)}')
        i = end - 1
    return ''.join(out) + code[i:]


def truth_nots(decls, code):
    """[(decls, code)]: `(x > 0's bit) == 0` as `test(x > 0) ? 0 : 1` with test
    an inline function that takes and returns a bool: only then GCC negates
    with cntlzw and not xori 1 (fn_007a1ad0, fn_00a5265c)."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    out, i, t = [], 0, code
    while fa and (m := re.compile(r'\((?=\(u32\)\(\((?:unsigned long long|u32)\)|\(u32\)\(-?__builtin_abs)').search(t, i)):
        i = m.start() + 1
        end = _close(t, m.start())
        if not end:
            continue
        q = re.fullmatch(r'(\(u32\)\((.*) >> (63|31)\)) == 0', t[i:end - 1]) or re.fullmatch(r'(\(u32\)\((.*)\) >> (31)) == 0', t[i:end - 1])
        if not q or not _balanced(q.group(1)):
            continue
        x = re.sub(r'^\(unsigned long long\)', '', q.group(2))
        while (w := re.match(r'^\((.*)\)$', x)) and _balanced(w.group(1)):
            x = w.group(1)
        if q.group(3) == '63' and (w := re.fullmatch(r'-\(long long\)\(int\)\((.*)\)', x)) and _balanced(w.group(1)):
            c = f'(int)({w.group(1)}) > 0'
        elif q.group(3) == '63' and (w := re.fullmatch(r'\(long long\)\(int\)\((.*)\) \+ -(\d+)', x)) and _balanced(w.group(1)):
            c = f'(int)({w.group(1)}) < {w.group(2)}'
        else:
            c = f'{q.group(1)} != 0'
        t = t[:m.start()] + f'(test_{fa.group(1)}({c}) ? 0 : 1)' + t[end:]
    if t == code:
        return []
    return [(list(decls) + [f'static inline bool test_{fa.group(1)}(bool b) {{ return b; }}'], t)]


def _equality_text(x, swap):
    """The comparison inside the machine idiom's X, `A ^ B`, `A - B` or X itself: (A, B)."""
    t = x.strip()
    while (w := re.match(r'^(?:\((?:u32|int)\))?\((.*)\)$', t)) and _balanced(w.group(1)):
        t = w.group(1)
    for op in (' ^ ', ' - '):
        i = t.find(op)
        while i > 0:
            if _balanced(t[:i]) and _balanced(t[i + 3:]):
                a, b = t[:i], t[i + 3:]
                while (w := re.match(r'^\((?:u32|int)\)\((.*)\)$', a)) and _balanced(w.group(1)):
                    a = w.group(1)
                while (w := re.match(r'^\((?:u32|int)\)\((.*)\)$', b)) and _balanced(w.group(1)):
                    b = w.group(1)
                a, b = f'(int)({a})', b if re.fullmatch(r'-?\d+', b) else f'(int)({b})'
                return (b, a) if swap else (a, b)
            i = t.find(op, i + 1)
    return f'(int)({t})', '0'


def equalities(code):
    """[code]: what GCC makes of a comparison's value, copied by the lifter,
    as the comparison: (abs(A ^ B) + -1) >> 31 is A == B, -abs(A ^ B) >> 31
    is A != B, -(X & 255) >> 31 is (u8)X != 0; both ways round, and
    `n = n + (A == B)` as `if (A == B) n++` (fn_003ca288)."""
    pats = [(re.compile(r'\(u32\)\(__builtin_abs\('), '=='), (re.compile(r'\(u32\)\(-__builtin_abs\('), '!='),
            (re.compile(r'\(u32\)\(-(?=\(int\)\(|\()'), '!=')]

    def rewrite(swap):
        t, i = code, 0
        while True:
            best = None
            for k, (q, op) in enumerate(pats):
                m = q.search(t, i)
                if m and (best is None or m.start() < best[0].start()):
                    best = (m, k, op)
            if not best:
                return t
            m, k, op = best
            i = m.start() + 1
            end = _close(t, m.start() + 5)
            if not end or not t.startswith(' >> 31', end):
                continue
            inner = t[m.start() + 6:end - 1]
            if k < 2:
                j = _close(inner, inner.index('('))
                if inner[j:] != (' + -1' if k == 0 else ''):
                    continue
                x = inner[inner.index('(') + 1:j - 1]
            else:
                x = inner[1:]
                q = re.match(r'^(?:\(int\))?\((.*)\)$', x)
                if not q or not _balanced(q.group(1)) or not re.search(r'& (?:0x[0-9a-f]{1,4}|\d+)\)*$', x):
                    continue                              # only known not to be negative
                y = q.group(1)
                f = re.fullmatch(r'\(u32\)\((.*)\) & 0x(ff|ffff)', y)
                x = f'(u{8 if f.group(2) == "ff" else 16})({f.group(1)})' if f and _balanced(f.group(1)) else y
            a, b = _equality_text(x, swap)
            new = f'({a} {op} {b})'
            e2 = end + 6
            t = t[:m.start()] + new + t[e2:]
            i = m.start()
    out = []
    for swap in (False, True):
        t = rewrite(swap)
        if t == code:
            return []
        out.append(t)
        y = re.sub(r'^( +)(v\d+) = \(int\)\(\(int\)\(\2\) \+ \(int\)\((\(.* [!=]= .*\))\)\);$', r'\1if (\3) {\n\1    \2 = (int)(\2 + 1);\n\1}', t, flags=re.M)
        if y != t:
            out.append(y)
    return list(dict.fromkeys(out))


def list_nodes(decls, code):
    """[(decls, code)]: a variable that walks a list, v = v->f_40, declared a
    pointer to a node with its fields, f_40 a node* too, and the tests of
    both as tests of pointers (fn_00049160)."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not fa:
        return []
    out = []
    for v in re.findall(r'^    (?:void\*|int|u32) (v\d+);$', code, re.M):
        if not (m := re.search(rf'^ +{v} = (?:\(\w+\*?\))?\(*(?:\((?:u32|int|void\*)\)\(*)*FIELD\((?:u32|void\*), {v}, (\d+)\)\)*;$', code, re.M)):
            continue
        link = int(m.group(1))
        mem = {link: 'node'}
        bad = False
        for q in re.finditer(rf'FIELD\(([\w ]+\*?), {v}, (\d+)\)', code):
            o, t = int(q.group(2)), q.group(1)
            if t not in _REC_SIZE or o in mem and o != link and _REC_SIZE[mem[o]] != _REC_SIZE[t]:
                bad = True
                break
            mem.setdefault(o, t)
        if bad:
            continue
        tag = f'node_{fa.group(1)}_{v}'
        pos, f = 0, []
        for o in sorted(mem):
            if o < pos:
                bad = True
                break
            if o > pos:
                f.append(f'char p{pos}[{o - pos}];')
            f.append(f'{tag}* f_{o:x};' if o == link else f'{mem[o]} f_{o:x};')
            pos = o + (4 if o == link else _REC_SIZE[mem[o]])
        if bad:
            continue
        t = re.sub(rf'^    (?:void\*|int|u32) {v};$', f'    {tag}* {v};', code, flags=re.M)
        t = re.sub(rf'^( +){v} = [^\n]*FIELD\((?:u32|void\*), {v}, {link}\)\)*;$', rf'\1{v} = {v}->f_{link:x};', t, flags=re.M)
        t = re.sub(rf'^( +){v} = (?!{v}->)(?:\((?:void\*|int|u32)\))?(.*);$', rf'\1{v} = ({tag}*)(\2);', t, flags=re.M)

        def ref(q):
            o = int(q.group(2))
            r = f'{v}->f_{o:x}'
            return r if o == link or mem[o] == q.group(1) or t.startswith(' = ', q.end()) else f'(*({q.group(1)}*)&{r})'
        t = re.sub(rf'FIELD\(([\w ]+\*?), {v}, (\d+)\)', ref, t)
        t = re.sub(rf'(?<![\w)])\((?:int|u32|void\*)\)\((?:\((?:u32|int|void\*)\)\()?({v}(?:->f_{link:x})?)\)?\) (==|!=) \((?:int|u32)\)\(0\)', r'\1 \2 0', t)
        t = re.sub(rf'^( +(?:if|while) \()\((?:int|u32)\)\((?:\((?:u32|int|void\*)\)\()?({v}(?:->f_{link:x})?)\)?\) (==|!=) \((?:int|u32)\)\(0\)', r'\1\2 \3 0', t, flags=re.M)
        t = re.sub(rf'\({v}\) ([-+*&|]) ', rf'((int){v}) \1 ', t)
        d2 = [f'struct {tag} {{ {" ".join(f)} }};'] + list(decls)
        # it starts at a parameter: that is a node as well
        q = re.search(rf'^ +{v} = \({tag}\*\)\(\(?(a\d+)\)?\);$', t, re.M)
        own = q and re.search(rf'\b(\w+\*|int|u32) {q.group(1)}\b(?=[,)])', t.split('\n', 1)[0])
        if own:
            a = q.group(1)
            all_ = dict(mem)
            fine = True
            for g in set(re.findall(rf'\b{a}->f_([0-9a-f]+)', t)):
                o, ty = int(g, 16), next((x for x in re.findall(rf'([\w*]+) f_{g};', ' '.join(d for d in decls if re.match(rf'\s*struct {own.group(1)[:-1]} \{{', d)))), None)
                if o not in all_:
                    fine = fine and ty in _REC_SIZE
                    all_[o] = ty
            pos, f3 = 0, []
            for o in sorted(all_) if fine else ():
                fine = fine and o >= pos
                if o > pos:
                    f3.append(f'char p{pos}[{o - pos}];')
                f3.append(f'{tag}* f_{o:x};' if o == link else f'{all_[o]} f_{o:x};')
                pos = o + (4 if o == link else _REC_SIZE[all_[o]])
            if fine:
                h3, _, r3 = t.partition('\n')
                t3 = re.sub(rf'(?<![\w]){re.escape(own.group(1))} {a}\b(?=[,)])', f'{tag}* {a}', h3) + '\n' + r3
                t3 = re.sub(rf'\((?:int|u32)\)\(({a}->f_{link:x})\) (==|!=) \((?:int|u32)\)\(0\)', r'(\1) \2 0', t3)
                out.append(([f'struct {tag} {{ {" ".join(f3)} }};'] + list(decls), t3))
        out.append((d2, t))
        # the field it starts from is a node* too
        for q in re.finditer(rf'^ +{v} = \({tag}\*\)\(\(*(?:\w+->)*\w+->(f_[0-9a-f]+)\)+;$', t, re.M):
            g = q.group(1)
            kinds = r'(?:u32|int|void\*)' if f'{g}->' in t else r'(?:u32|int|void\*|unk_\w+\*)'
            hits = [i for i, d in enumerate(d2) if i and re.search(rf'\b{kinds} {g};', d)]
            if len(hits) == 1:
                d3 = list(d2)
                d3[hits[0]] = re.sub(rf'\b{kinds} {g};', f'{tag}* {g};', d3[hits[0]])
                t3 = re.sub(rf'\((?:int|u32)\)\(((?:\w+->)+{g})\) (==|!=) \((?:int|u32)\)\(0\)', r'(\1) \2 0', t)
                out.append((d3, t3))
                y = re.sub(r'(\n( +)if \((\(.*\)) == 0\) \{\n\2    return \(\w+\*?\))\3;', r'\1(0);', t3)
                if y != t3:
                    out.append((d3, y))
                break
    for d, t in list(out):                                    # what it is compared with is a node* as well
        for q in list(re.finditer(r'\((?:int|u32)\)\((?P<a>[av]\d+)\) (?P<o>==|!=) \((?:int|u32)\)\((?P<b>[av]\d+)\)', t))[:2]:
            tag = re.search(rf'^    (node_\w+)\* (?:{q["a"]}|{q["b"]});$', t, re.M)
            other = q['a'] if tag and tag.group(0).endswith(f' {q["b"]};') else q['b']
            if tag and other[0] == 'a':
                for x, y_ in ((q['a'], q['b']), (q['b'], q['a'])):
                    y = t[:q.start()] + f'{x} {q["o"]} {y_}' + t[q.end():]
                    h2, _, r2 = y.partition('\n')
                    out.append((d, re.sub(rf'(?<![\w*])(?:int|u32|void\*|\w+\*) {other}\b(?=[,)])', f'{tag.group(1)}* {other}', h2) + '\n' + r2))
    for d, t in list(out):
        for y in typed_returns(d, t)[:1]:
            out.append((d, y))
    return out[:30]


def typed_returns(decls, code):
    """[code]: `void* fn(..)` declared to return the type of the pointer it
    returns, a node* or record*: the conversion to void* is a copy to GCC
    (fn_0099cdd0: `mr r3,r0` out of place)."""
    head, _, body = code.partition('\n')
    if not head.startswith('void* fn_'):
        return []
    types = {}
    for x in re.findall(r'^ +return \(void\*\)\((.*)\);$', body, re.M):
        while (w := re.match(r'^\((.*)\)$', x)) and _balanced(w.group(1)):
            x = w.group(1)
        t = None
        if re.fullmatch(r'[va]\d+', x):
            q = re.search(rf'^    (\w+)\* {x};$', body, re.M) or re.search(rf'\b(\w+)\* {x}\b(?=[,)])', head)
            t = q and q.group(1)
        elif (q := re.fullmatch(r'(?:\w+->)+(f_[0-9a-f]+)', x)) or (q := re.fullmatch(r'\(&g_\w+\)->(?:\w+->)*(f_[0-9a-f]+)', x)):
            hits = {y for d in decls for y in re.findall(rf'\b(\w+)\* {q.group(1)};', d)}
            t = hits.pop() if len(hits) == 1 else None
        elif (q := re.match(r'&\(\((\w+)\*\)', x)):
            t = q.group(1)
        if t and t != 'void':
            types[t] = types.get(t, 0) + 1
    out = []
    for t in sorted(types, key=types.get, reverse=True)[:3]:
        out.append(re.sub(r'^( +return )\(void\*\)', rf'\1({t}*)', t.join(['', '*' + head[5:]]) + '\n' + body, flags=re.M))
    return out


def _not(cond):
    """!(cond), with a simple comparison turned round."""
    q = re.fullmatch(r'((?:\(\w+\*?\))?\(.*\)|\(.*\)) (==|!=|<=|>=|<|>) ((?:\(\w+\*?\))?\(.*\)|-?\d+)', cond)
    if q and _balanced(q.group(1)) and _balanced(q.group(3)) and not re.search(r'&&|\|\|', cond):
        op = {'==': '!=', '!=': '==', '<=': '>', '>=': '<', '<': '>=', '>': '<='}[q.group(2)]
        return f'{q.group(1)} {op} {q.group(3)}'
    return f'!({cond})'


def _tested_last(code):
    """`for (;;) { ..; if (C) { x = ..; break; } }` as do { .. } while (!C); x = ..;"""
    lines = code.split('\n')
    for h in range(len(lines) - 1, 0, -1):
        m = re.fullmatch(r'( +)for \(;;\) \{', lines[h])
        if not m:
            continue
        pad = m.group(1)
        e = next((k for k in range(h + 1, len(lines)) if lines[k] == pad + '}'), None)
        if e is None or lines[e - 1] != pad + '    }' or lines[e - 2] != pad + '        break;':
            continue
        k = e - 3
        while k > h and re.fullmatch(rf'{pad}        v\d+ = .*;', lines[k]):
            k -= 1
        q = re.fullmatch(rf'{pad}    if \((.*)\) \{{', lines[k])
        if not q or any(re.match(r' +(?:break|continue);', y) for y in lines[h + 1:k]):
            continue
        lines = lines[:h] + [pad + 'do {'] + lines[h + 1:k] + [f'{pad}}} while ({_not(q.group(1))});'] + [y[8:] for y in lines[k + 1:e - 2]] + lines[e + 1:]
    return '\n'.join(lines)


def peeled_lists(code):
    """[code]: a search through a list with its first turn taken out,
    `if (X) { if (X is it) FOUND; else { v = X; for (;;) { if (!v->n) LOST;
    v = v->n; if (v is it) break; } FOUND } }`, as v = X; while (v) { if (v
    is it) FOUND; v = v->n; } LOST (fn_00049bb4, fn_0095c338)."""
    lines = code.split('\n')
    out = []
    cast = r'\((?:int|u32|void\*|char\*|\w+\*)\)'
    bare = lambda t: re.sub(cast + '|[()\\s]', '', t)
    for h in range(1, len(lines) - 3):
        m = re.fullmatch(r'( +)for \(;;\) \{', lines[h])
        c = re.fullmatch(r' +if \(\(int\)\((.*FIELD\((?:u32|void\*), (v\d+), (\d+)\)\)*)\) == \(int\)\(0\)\) \{', lines[h + 1]) if m else None
        if not c or not _balanced(c.group(1)):
            continue
        pad, link, v = m.group(1), c.group(1), c.group(2)
        core = f'FIELD(u32, {v}, {c.group(3)})'
        e = next((k for k in range(h + 1, len(lines)) if lines[k] == pad + '}'), None)
        w = next((k for k in range(h + 2, len(lines)) if lines[k] == pad + '    }'), None)
        if e is None or w is None or w > e:
            continue
        lost = [y[8:] for y in lines[h + 2:w] if y.strip() != 'break;' and not re.match(rf'^ +{v} = ', y)]
        body = lines[w + 1:e]
        nxt = [i for i, y in enumerate(body) if re.fullmatch(rf'{pad}    {v} = (?:\(\w+\*?\))?\(*(?:\(u32\)\()?FIELD\((?:u32|void\*), {v}, {c.group(3)}\)\)*;', y)]
        if len(nxt) != 1:
            continue
        step = body[nxt[0]]
        body = [y.replace(core, v).replace(f'(u32)({v})', v) for i, y in enumerate(body) if i != nxt[0]]
        g = h
        while g > 0 and re.fullmatch(rf'{pad}v\d+ = .*;', lines[g - 1]):
            g -= 1
        ini = [y for y in lines[g:h] if re.match(rf'^ +{v} = ', y)]
        others = [y for y in lines[g:h] if y not in ini]
        if not ini:
            continue
        x0 = bare(ini[0].split(' = ', 1)[1].rstrip(';'))
        end = next((k for k in range(e + 1, len(lines)) if lines[k].startswith(pad[4:] + '}')), None)
        after = lines[e + 1:end]
        if body[-2:] == [pad + '        break;', pad + '    }']:
            body = body[:-2] + ['        ' + y for y in after] + [pad + '    }']
            if not after or 'return' not in after[-1]:
                continue
            after = []
        loop = others + ini + [f'{pad}while ((int)({v}) != (int)(0)) {{'] + body + [step, pad + '}'] + [pad + y.lstrip() for y in lost]
        # (a) inside the else of the first test, inside the guard
        if lines[g - 1] == pad[4:] + '} else {' and len(pad) >= 12 and lines[end] == pad[4:] + '}':
            f = next((k for k in range(g - 2, 0, -1) if re.fullmatch(rf'{pad[4:]}if \(.*\) \{{', lines[k])), None)
            if f and re.fullmatch(rf'{pad[8:]}if \(.*\) \{{', lines[f - 1]) and x0 in bare(lines[f - 1]) and lines[end + 1] == pad[8:] + '}':
                out.append('\n'.join(lines[:f - 1] + [y[8:] for y in loop] + ([] if lost and 'return' in lost[-1] else after) + lines[end + 2:]))
            if f:
                out.append('\n'.join(lines[:f] + [y[4:] for y in loop] + lines[end + 1:]))
        # (b) after `if (!X) return ..; if (X is it) FOUND`
        k, tests = g, []
        while k > 2 and lines[k - 1] == pad + '}':
            j = next((j for j in range(k - 2, 0, -1) if lines[j].startswith(pad) and not lines[j].startswith(pad + ' ')), None)
            if j is None or not re.fullmatch(rf'{pad}if \(.*\) \{{', lines[j]) or x0 not in bare(lines[j]) or 'return' not in lines[k - 2]:
                break
            tests.append(j)
            k = j
        for j in tests:
            out.append('\n'.join(lines[:j] + loop + lines[e + 1:]))
    out = [re.sub(r'(\n +return [^\n]*;)(?:\n +return [^\n]*;)+', r'\1', y) for y in out]
    return list(dict.fromkeys(out))[:12]


def rotated_whiles(code):
    """[code]: `if (p->n) { x = p->n; do { p = x; .. x = x->n; } while (x); }
    else ..`, a while loop GCC turned round, with the value it tests kept
    from one turn to the next: while (p->n) { p = p->n; .. } (fn_00049160;
    fn_00a43778, a strlen; fn_0099cdd0). x goes when it is always the same
    field of p; the guard goes in every version but the last."""
    lines = _tested_last(code).split('\n')
    out = []
    cast = r'\((?:int|u32|u16|u8|void\*|char\*|signed char|short|\w+\*)\)'
    bare = lambda t: re.sub(cast + '|[()\\s]', '', t)
    word = lambda v, by, t: re.sub(rf'(?<![\w>.]){v}\b', lambda _: by, t)
    for e, x in enumerate(lines):
        m = re.match(r'^( +)\} while \((.*)\);$', x)
        if not m or re.search(r'--|\+\+', m.group(2)):
            continue
        pad, cond = m.groups()
        h = next((k for k in range(e - 1, 0, -1) if lines[k] == pad + 'do {'), None)
        if h is None:
            continue
        t = e
        tail = []
        while t > h + 1 and (q := re.fullmatch(rf'{pad}    (v\d+) = (.*);', lines[t - 1])) and q.group(1) not in [v for v, _ in tail]:
            tail.insert(0, (q.group(1), q.group(2)))
            t -= 1
        first = h
        init = {}
        while first > 0 and (q := re.fullmatch(rf'{pad}(v\d+) = (.*);', lines[first - 1])) and q.group(1) not in init:
            init[q.group(1)] = q.group(2)
            first -= 1
        # values at the end of a turn, from those at its start
        val = {}
        for v, ex in tail:
            for w, by in val.items():
                ex = word(w, f'({by})' if not re.fullmatch(r'\w+', by) else by, ex)
            val[v] = ex
        body = lines[h + 1:t]
        gone = {}
        for v, ex in val.items():
            if v not in init:
                continue
            for w, by in val.items():
                if w == v or w not in init:
                    continue
                if bare(by) == v and re.search(rf'\b{v}\b', ex) and not re.search(rf'\b{w}\b', ex):
                    gone[v] = word(v, w, ex)
                elif (q := re.fullmatch(rf'{w}\+(-?\d+)', bare(by))) and (r := re.search(rf'FIELD\(([\w ]+\*?), (?:\(char\*\))?{w}(?: \+ (-?\d+))?, (\d+)\)', ex)) and ex.count(w) == 1:
                    at = int(r.group(2) or 0) + int(r.group(3)) - int(q.group(1))
                    ref = f'FIELD({r.group(1)}, {w}, {at})' if at >= 0 else f'FIELD({r.group(1)}, (char*){w} + {at}, 0)'
                    gone[v] = ex[:r.start()] + ref + ex[r.end():]
        if len(gone) == len(val) and gone:
            gone.popitem()
        for drop in ([gone, {}] if gone else [{}]):
            sub = lambda y: y
            c2, b2, t2 = cond, list(body), [(v, ex) for v, ex in tail if v not in drop]
            for v, by in drop.items():
                c2 = word(v, by, c2)
                b2 = [word(v, by, y) for y in b2]
                t2 = [(w, word(v, by, ex)) for w, ex in t2]
            i2 = [y for y in lines[first:h] if re.match(r' *(v\d+)', y).group(1) not in drop]
            loop = [f'{pad}while ({c2}) {{'] + b2 + [f'{pad}    {v} = {ex};' for v, ex in t2] + [pad + '}']
            core = [bare(init[v]) for v in list(drop) + [v for v in init if re.search(rf'\b{v}\b', cond)] if v in init]
            g = first - 1
            done = False
            if len(pad) > 4 and re.match(rf'^{pad[4:]}if \(.*\) \{{$', lines[g]) and any(c and c in bare(lines[g]) for c in core):
                c = next((k for k in range(e + 1, len(lines)) if lines[k].startswith(pad[4:] + '}')), None)
                post = lines[e + 1:c]
                stop, ok = c + 1, True
                if lines[c] == pad[4:] + '} else {':
                    f = next((k for k in range(c + 1, len(lines)) if lines[k] == pad[4:] + '}'), None)
                    other = lines[c + 1:f]
                    names = {q.group(1) for y in post if (q := re.match(r'^ *(v\d+) = ', y))}
                    ok = other == post or all((q := re.match(r'^ *(v\d+) = ', y)) and q.group(1) in names for y in other)
                    stop = f + 1
                elif lines[c] != pad[4:] + '}':
                    ok = False
                if ok:
                    out.append('\n'.join(lines[:g] + [y[4:] for y in i2 + loop + post] + lines[stop:]))
                    done = True
            elif lines[g] == pad + '}':                       # if (!x) return ..; before it
                k = next((k for k in range(g - 1, 0, -1) if lines[k].startswith(pad) and not lines[k].startswith(pad + ' ')), None)
                if k and re.match(rf'^{pad}if \(.*\) \{{$', lines[k]) and k == g - 2 and 'return' in lines[g - 1] and any(c and c in bare(lines[k]) for c in core):
                    out.append('\n'.join(lines[:k] + i2 + loop + lines[e + 1:]))
                    done = True
            out.append('\n'.join(lines[:first] + i2 + loop + lines[e + 1:]))
    return list(dict.fromkeys(out))[:24]


def _indexed_records(code, v, tag):
    """The code of stepped_records with v (a tag*, v++ at the end of a counted
    loop) gone: X[i].f_c each time; or X[i] in the tests and v = &X[i] at the
    start of a block with several uses (fn_00018da8, fn_0011f1b4)."""
    lines = code.split('\n')
    st = [i for i, x in enumerate(lines) if x.strip() == f'{v}++;']
    ini = [i for i, x in enumerate(lines) if re.match(rf'^ +{v} = ', x)]
    if len(st) != 1 or len(ini) != 1 or ini[0] > st[0]:
        return []
    ind = len(lines[st[0]]) - len(lines[st[0]].lstrip())
    h = next((k for k in range(st[0], 0, -1) if re.match(rf'^ {{{ind - 4}}}\S', lines[k])), None)
    m = re.match(r'^ +for \((v\d+) = 0; .*; \1\+\+\) \{$', lines[h]) if h else None
    e = next((k for k in range(st[0], len(lines)) if lines[k] == ' ' * (ind - 4) + '}'), None)
    if not m or e is None or h < ini[0] or any(re.search(rf'\b{v}\b', x) for x in lines[e:] + lines[ini[0] + 1:h]):
        return []
    x = re.match(rf'^ +{v} = (.*);$', lines[ini[0]]).group(1)
    el = f'{x}[{m.group(1)}]' if x.endswith('->r') else f'({x})[{m.group(1)}]'

    def sub(t):
        t = re.sub(rf'\b{v}->', lambda _: el + '.', t)
        return re.sub(rf'\b{v}\b', lambda _: f'(&{el})', t)
    drop = {ini[0], st[0]}
    decl = next(i for i, y in enumerate(lines) if re.fullmatch(rf'    \S+ {v};', y))
    out = ['\n'.join(sub(y) if h < i < e else y for i, y in enumerate(lines) if i not in drop and i != decl)]
    k = h + 1
    while k < e and len(out) < 4:
        if re.match(r'^ +if \(.*\) \{$', lines[k]):
            pad = re.match(r' *', lines[k]).group(0)
            c = next(j for j in range(k + 1, e + 1) if lines[j].startswith(pad + '}'))
            if sum(len(re.findall(rf'\b{v}\b', y)) for y in lines[k + 1:c]) > 1:
                out.append('\n'.join((y if k < i < c else sub(y) if h < i < e else y) + (f'\n{pad}    {v} = &{el};' if i == k else '')
                                     for i, y in enumerate(lines) if i not in drop))
        k += 1
    return out


def _merge_steps(code):
    """The code with the pointers GCC steps side by side made one: b = X + 5748
    beside a = X + 5778, both + 112 a turn, is a + -30 (fn_00018da8); and an
    offset stepped from 0 and added to X each time, X + v, a pointer from X
    (fn_005c2238)."""
    ty_ = r'(?:void\*|int|u32|char\*)'
    # offsets first
    for m in list(re.finditer(rf'^( +)(v\d+) = \((?:int|u32)\)\(\2 \+ (\d+)\);$', code, re.M)):
        v = m.group(2)
        if int(m.group(3)) < 2 or not re.search(rf'^ +{v} = \((?:int|u32)\)\(0\);$', code, re.M) or len(re.findall(rf'^ +{v} = ', code, re.M)) != 2:
            continue
        uses = re.findall(rf'\(char\*\)([\w>-]+|\((?:\w+->)*\w+\)) \+ \(int\)\({v}\)', code)
        alt = re.findall(rf'\(int\)\({v}\) \+ \(int\)\(((?:\w+->)*\w+)\)', code)
        if len(set(uses + alt)) != 1 or len(uses + alt) + 4 != len(re.findall(rf'\b{v}\b', code)):     # declaration, start, step twice
            continue
        base = (uses + alt)[0]
        t = re.sub(rf'\(char\*\)(?:[\w>-]+|\((?:\w+->)*\w+\)) \+ \(int\)\({v}\)', v, code)
        t = re.sub(rf'\(int\)\({v}\) \+ \(int\)\((?:\w+->)*\w+\)', v, t)
        t = re.sub(rf'^( +){v} = \((?:int|u32)\)\(0\);$', rf'\1{v} = (void*)({base});', t, flags=re.M)
        t = re.sub(rf'^( +){v} = \((?:int|u32)\)\({v} \+ (\d+)\);$', rf'\1{v} = (void*)((char*){v} + \2);', t, flags=re.M)
        code = re.sub(rf'^    (?:int|u32) {v};$', f'    void* {v};', t, flags=re.M)

    def start(v):
        q = re.findall(rf'^( +){v} = (.*);$', code, re.M)
        st = [x for _, x in q if re.search(rf'\b{v}\b', x)]
        i = [x for _, x in q if not re.search(rf'\b{v}\b', x)]
        if len(q) != 2 or len(st) != 1 or len(i) != 1:
            return None
        n = re.fullmatch(rf'\({ty_}\)\((?:\(char\*\))?{v} \+ (-?\d+)\)', st[0])
        x = i[0]
        while (w := re.match(r'^(?:\((?:void\*|u32|int|char\*)\))?\((.*)\)$', x)) and _balanced(w.group(1)):
            x = w.group(1)
        if (w := re.fullmatch(r'&(.*)->f_([0-9a-f]+)', x)) and _balanced(w.group(1)):
            x, at = w.group(1), int(w.group(2), 16)
        elif (w := re.fullmatch(r'(?:\(char\*\))?(.*?) \+ (-?\d+)', x)) and _balanced(w.group(1)):
            x, at = w.group(1), int(w.group(2))
        else:
            at = 0
        x = re.sub(r'^\((\w+)\)$', r'\1', x)
        return (x, int(n.group(1)), at) if n else None
    kept = {}
    for v in re.findall(rf'^    {ty_} (v\d+);$', code, re.M):
        r = start(v)
        if not r or abs(r[1]) < 2:
            continue
        x, n, at = r
        if (x, n) not in kept:
            # an address kept in a variable: v0 = a0->f_4; v14 = v0
            kept[(x, n)] = (v, at)
            continue
        a, at0 = kept[(x, n)]
        d = at - at0
        t = re.sub(rf'^ +{v} = .*;\n', '', code, flags=re.M)
        t = re.sub(rf'^    {ty_} {v};\n', '', t, flags=re.M)
        t = re.sub(rf'\(char\*\){v} \+ (-?\d+)', lambda q: f'(char*){a} + {d + int(q.group(1))}', t)
        code = re.sub(rf'\b{v}\b', f'(char*){a} + {d}' if d else a, t)
    return code


def stepped_records(decls, code):
    """stepped_records_in on the code as it is and with its stepped pointers merged."""
    m = _merge_steps(code)
    return (stepped_records_in(decls, m) if m != code else []) + stepped_records_in(decls, code)


def stepped_records_in(decls, code):
    """[(decls, code)]: a pointer stepped through a loop (v = v + 112), read at
    offsets on both sides of it (v + -24, v + 10), as the record pointer it
    is: rec* v; .. v->f_22 .. v++. GCC moves the pointer to the field it
    reads first and makes the others relative to that (fn_00018c8c). The
    record starts at the lowest address used, or where v starts."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not fa:
        return []
    out, built = [], []
    ty_ = r'(?:void\*|int|u32|char\*)'
    for m in re.finditer(rf'^( +)(v\d+) = \(({ty_})\)\((?:\(char\*\))?\2 \+ (-?\d+)\);$', code, re.M):
        v, size = m.group(2), int(m.group(4))
        if any(b[0] == v for b in built) or abs(size) < 2 or abs(size) > 4096:
            continue
        sets = list(re.finditer(rf'^( +){v} = (.*);$', code, re.M))
        steps = [q for q in sets if q.group(0).strip() == m.group(0).strip()]
        inits = [q for q in sets if q not in steps]
        if not inits or not re.search(rf'^    {ty_} {v};$', code, re.M):
            continue
        rest = code
        spans = sorted([(q.start(), q.end()) for q in sets] + [re.search(rf'^    {ty_} {v};$', code, re.M).span()])
        uses, ok, i = [], True, 0
        pat = re.compile(rf'FIELD\(([\w ]+\*?), (?:{v}|\(char\*\){v} \+ (-?\d+)|\({v}\)), (\d+)\)|\(char\*\){v} \+ (-?\d+)(?!\d)|(?<![\w>.]){v}\b')
        for q in pat.finditer(code):
            if any(a <= q.start() < b for a, b in spans):
                continue
            if q.group(1):
                uses.append((q.start(), q.end(), q.group(1), int(q.group(2) or 0) + int(q.group(3)), int(q.group(2) or 0)))
            elif q.group(4):
                uses.append((q.start(), q.end(), None, int(q.group(4)), int(q.group(4))))
            else:
                uses.append((q.start(), q.end(), None, 0, 0))
        if any(re.search(rf'\b{v}\b', q.group(2)) for q in inits) or not any(u[2] for u in uses):
            continue
        if any(u[2] and u[2] not in _REC_SIZE for u in uses):
            continue
        built.append((v, size, uses, inits, steps))
    for v, size, uses, inits, steps in built[:4]:
        span = abs(size)
        lows = [min(u[4] for u in uses), min(u[3] for u in uses)]
        if lows[1] >= 0 and max(u[3] + _REC_SIZE.get(u[2], 1) for u in uses) <= span:
            lows.insert(0, 0)
        for low in dict.fromkeys(lows):
            mem = {}
            for u in uses:
                if u[2]:
                    mem.setdefault(u[3] - low, u[2])
            if any(_REC_SIZE[mem[u[3] - low]] != _REC_SIZE[u[2]] for u in uses if u[2]) or any(o + _REC_SIZE[t] > span or o < 0 for o, t in mem.items()):
                continue
            pos, f = 0, []
            for o in sorted(mem):
                if o < pos:
                    f = None
                    break
                if o > pos:
                    f.append(f'char p{pos}[{o - pos}];')
                f.append(f'{mem[o]} f_{o:x};')
                pos = o + _REC_SIZE[mem[o]]
            if f is None:
                continue
            if pos < span:
                f.append(f'char p{pos}[{span - pos}];')
            tag = f'srec_{fa.group(1)}_{v}'
            edits = []
            for a, b, t, o, _ in uses:
                if t:
                    new = f'{v}->f_{o - low:x}'
                    if t != mem[o - low] and code[b:b + 3] != ' = ':
                        new = f'(*({t}*)&{new})'
                elif o == low:
                    new = f'(char*){v}' if code[a] == '(' else f'(int)({v})' if re.match(r' [-+*&|<>] ', code[b:b + 3]) else v
                elif o - low in mem:
                    new = f'(char*)(&{v}->f_{o - low:x})'
                else:
                    new = f'(char*){v} + {o - low}'
                edits.append((a, b, new))
            for q in steps:
                edits.append((q.start(), q.end(), f'{q.group(1)}{v}{"++" if size > 0 else "--"};'))
            extra, unsign = [], set()
            for n, q in enumerate(inits):
                x, at = q.group(2), low
                while (w := re.match(r'^(?:\((?:void\*|u32|int|char\*)\))?\((.*)\)$', x)) and _balanced(w.group(1)):
                    x = w.group(1)
                if (w := re.fullmatch(r'(?:\(char\*\))?(.*?) \+ (-?\d+)', x)) and _balanced(w.group(1)):
                    x, at = w.group(1), low + int(w.group(2))
                elif (w := re.fullmatch(r'&(.*)->f_([0-9a-f]+)', x)) and _balanced(w.group(1)):
                    x, at = w.group(1), low + int(w.group(2), 16)
                    x = x if at else f'({x})'
                if at > 0:                                    # an array inside the object
                    b = f'{tag}_o{n}'
                    extra.append(f'struct {b} {{ char p[{at}]; {tag} r[1]; }};')
                    new = f'(({b}*)({x}))->r'
                    if re.fullmatch(r'a\d+', x):
                        unsign.add(x)
                else:
                    new = f'({tag}*)({x})' if at == 0 else f'({tag}*)((char*)({x}) + {at})'
                edits.append((q.start(), q.end(), f'{q.group(1)}{v} = {new};'))
            q = re.search(rf'^    {ty_} {v};$', code, re.M)
            edits.append((q.start(), q.end(), f'    {tag}* {v};'))
            c2 = code
            for a, b, new in sorted(edits, reverse=True):
                c2 = c2[:a] + new + c2[b:]
            c2 = re.sub(rf'\((?:int|u32)\)\({v}\) \+ ', f'(int)({v}) + ', c2)
            for x in unsign:                                  # int a0 would be sign-extended for it
                h2, _, r2 = c2.partition('\n')
                c2 = re.sub(rf'\bint {x}\b(?=[,)])', f'u32 {x}', h2) + '\n' + r2
            out.append(([f'struct {tag} {{ {" ".join(f)} }};'] + extra + list(decls), c2))
            for y in _indexed_records(c2, v, tag):
                out.append((out[-1][0], y))
    return out[:20]


def peeled_searches(decls, code):
    """[(decls, code)]: a search whose first test GCC took out of the loop,
    `if (X->k == a1) FOUND(X) else { p = X + 1; v = N; for (;;) { if (--v == 0)
    NOT_FOUND; k = p->k; q = p; p++; if (k == a1) break; } FOUND(q) }`, as
    for (i = 0; i < N; i++) if (X[i].k == a1) FOUND(&X[i]); NOT_FOUND
    (fn_002a9a6c: the array read from its object each time)."""
    fa = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    lines = code.split('\n')
    cast = r'\((?:int|u32|u16|u8|void\*|char\*|\w+\*)\)'
    bare = lambda t: re.sub(cast + '|[()\\s]', '', t)
    out = []
    for h in range(1, len(lines) - 1):
        m = re.fullmatch(r'( +)for \(;;\) \{', lines[h])
        c = re.fullmatch(r' +if \(--(v\d+) == 0\) \{', lines[h + 1]) if m else None
        if not c or not fa:
            continue
        pad, cnt = m.group(1), c.group(1)
        e = next((k for k in range(h + 1, len(lines)) if lines[k] == pad + '}'), None)
        w = next((k for k in range(h + 2, len(lines)) if lines[k] == pad + '    }'), None)
        if e is None or w is None or lines[e - 1] != pad + '    }' or lines[e - 2] != pad + '        break;':
            continue
        lost = [y[8:] for y in lines[h + 2:w]]
        cond = re.fullmatch(rf'{pad}    if \((.*)\) \{{', lines[e - 3])
        if not cond:
            continue
        sets = [re.fullmatch(rf'{pad}    (v\d+) = (.*);', y) for y in lines[w + 1:e - 3]]
        if not all(sets):
            continue
        sets = [(q.group(1), q.group(2)) for q in sets]
        g = h
        init = {}
        while g > 0 and (q := re.fullmatch(rf'{pad}(v\d+) = (.*);', lines[g - 1])):
            init[q.group(1)] = q.group(2)
            g -= 1
        step = next(((v, int(q.group(1))) for v, x in sets if (q := re.fullmatch(rf'{v}\+(-?\d+)', bare(x)))), None)
        if step is None or cnt not in init:
            continue
        p, size = step
        here = next((v for v, x in sets if bare(x) == p and v != p), None)       # the element tested
        if here is None or here not in init or size < 1:
            continue
        x0, limit = init[here], init[cnt]
        loads = {v: x for v, x in sets if v not in (p, here)}
        test = cond.group(1)
        for v, x in loads.items():
            test = re.sub(rf'\b{v}\b', lambda _: re.sub(rf'\b{p}\b', here, x), test)
        # what follows the loop, to the end of the else branch
        end = next((k for k in range(e + 1, len(lines)) if lines[k] == pad[4:] + '}'), None)
        if end is None or lines[g - 1] != pad[4:] + '} else {':
            continue
        found = lines[e + 1:end]
        if not found or not re.match(rf'{pad}return\b', found[-1]):
            continue
        first = next((k for k in range(g - 2, 0, -1) if re.fullmatch(rf'{pad[4:]}if \(.*\) \{{', lines[k])), None)
        if first is None or any(re.search(rf'\b{v}\b', y) for v in loads for y in found):
            continue
        # the uses of the element
        body = '\n'.join([test] + found)
        mem = {}
        for q in re.finditer(rf'FIELD\(([\w ]+\*?), {here}, (\d+)\)', body):
            mem.setdefault(int(q.group(2)), q.group(1))
        if any(t not in _REC_SIZE or o + _REC_SIZE[t] > size for o, t in mem.items()):
            continue
        pos, f = 0, []
        for o in sorted(mem):
            if o < pos:
                f = None
                break
            f += ([f'char p{pos}[{o - pos}];'] if o > pos else []) + [f'{mem[o]} f_{o:x};']
            pos = o + _REC_SIZE[mem[o]]
        if not f:
            continue
        f += [f'char p{pos}[{size - pos}];'] if pos < size else []
        tag = f'prec_{fa.group(1)}_{here}'
        d2 = [f'struct {tag} {{ {" ".join(f)} }};'] + list(decls)
        guard = None
        for k in range(first - 1, max(first - 2, 0), -1):
            if re.fullmatch(rf'{pad[8:]}if \(.*\) \{{', lines[k]) and len(pad) >= 12 and bare(limit) in bare(lines[k]) and re.search(r'(?:!=|>) (?:\(\w+\))?\(?0\)*\) \{$', lines[k]):
                guard = k
        for elem in ('direct', 'local'):
            el = f'(({tag}*)({x0}))[{cnt}]'
            ptr = here
            b2 = re.sub(rf'FIELD\(([\w ]+\*?), {here}, (\d+)\)', lambda q: (f'{el}.f_{int(q.group(2)):x}' if elem == 'direct' else f'{ptr}->f_{int(q.group(2)):x}'), body)
            if elem == 'direct':
                b2 = re.sub(rf'\b{here}\b', lambda _: f'(&{el})', b2)
            t2, *found2 = b2.split('\n')
            q = pad[4:]
            loop = [f'{q}for ({cnt} = 0; (int)({cnt}) < (int)({limit}); {cnt}++) {{']
            if elem == 'local':
                loop.append(f'{q}    {here} = &{el};')
            loop += [f'{q}    if ({t2}) {{'] + ['    ' + y for y in found2] + [f'{q}    }}', q + '}'] + [q + y for y in lost]
            versions = []
            if guard is not None and end + 1 < len(lines) and lines[end + 1] == pad[8:] + '}':
                versions.append(lines[:guard] + [y[4:] for y in loop] + lines[end + 2:])
            versions.append(lines[:first] + loop + lines[end + 1:])
            for y in versions:
                t = '\n'.join(y)
                if elem == 'local':
                    t = re.sub(rf'^    (?:void\*|int|u32) {here};$', f'    {tag}* {here};', t, flags=re.M)
                sgn = t
                t = re.sub(rf'^    u32 {cnt};$', f'    int {cnt};', t, flags=re.M)
                q = re.search(r'->(f_[0-9a-f]+)\)*$', x0)       # the array's pointer tested as a pointer
                hits = [i for i, d in enumerate(d2) if q and re.search(rf'(?:u32|int|\w+\*) {q.group(1)};', d)]
                d3 = None
                if len(hits) == 1:
                    d3 = list(d2)
                    d3[hits[0]] = re.sub(rf'\b(?:u32|int) {q.group(1)};', f'void* {q.group(1)};', d3[hits[0]])
                    fix = lambda z: re.sub(rf'\((?:int|u32)\)\(((?:\w+->)+{q.group(1)})\) (==|!=) \((?:int|u32)\)\(0\)', r'(\1) \2 0', z)
                for z in (t, sgn.replace(f'(int)({cnt}) < (int)(', f'(u32)({cnt}) < (u32)(')):
                    out.append((d2, z))
                    if d3 and fix(z) != z:
                        out.append((d3, fix(z)))
                    if d3:                                    # .. and declared an array of these records
                        d4 = [re.sub(rf'\b(?:u32|int|\w+\*) {q.group(1)};', f'{tag}* {q.group(1)};', d) if i == hits[0] else d for i, d in enumerate(d3)]
                        out.append((d4, fix(z).replace(f'(({tag}*)({x0}))', bare(x0) if re.fullmatch(r'[\w>-]+', bare(x0)) else x0)))
    out = [(d, re.sub(r'\n( *)(return [^\n]*;)(?:\n +return [^\n]*;| +v\d+ = [^\n]*;)+(?=\n *\})', r'\n\1\2', z)) for d, z in out]
    for d, z in list(out):                                    # one return after the block, not one more in it
        y = re.sub(r'\n( +)    (return [^\n]*;)\n\1\}\n\1\2', r'\n\1}\n\1\2', z)
        if y != z:
            out.append((d, y))
    for d, z in list(out):
        if z.startswith('void* fn_'):
            out.append((d, re.sub(r'\breturn \(void\*\)', 'return (u32)', 'u32' + z[5:])))
    return out[:90]


def _ctr_loops(code):
    """`for (;;) { BODY; if (--v == 0) { STEP; break; } STEP }`, a loop on the
    count register, as the do .. while (N != ++v) it is: v from 0, N the
    value v had (fn_0043aeb8). Also do .. while (--v)."""
    lines = code.split('\n')
    for h in range(len(lines) - 1, 0, -1):
        m = re.match(r'^( *)for \(;;\) \{$', lines[h])
        d = re.match(r'^( *)do \{$', lines[h])
        if not m and not d:
            continue
        pad = (m or d).group(1)
        e = next((k for k in range(h + 1, len(lines)) if lines[k].startswith(pad + '}')), None)
        if e is None:
            continue
        if d:
            q = re.fullmatch(rf'{pad}\}} while \(--(v\d+)(?: != 0)?\);', lines[e])
            if not q:
                continue
            v, body, step = q.group(1), lines[h + 1:e], []
        else:
            c = next((k for k in range(e - 1, h, -1) if (q := re.fullmatch(rf'{pad}    if \(--(v\d+) == 0\) \{{', lines[k]))), None)
            if c is None:
                continue
            v = q.group(1)
            w = next(k for k in range(c + 1, e + 1) if lines[k] == pad + '    }')
            if lines[w - 1] != pad + '        break;':
                continue
            leave, step = [y[4:] for y in lines[c + 1:w - 1]], lines[w + 1:e]
            if leave != step[:len(leave)] and leave:
                continue
            body = lines[h + 1:c]
        if any(re.search(rf'\b{v}\b', y) for y in body + step):
            continue
        k = next((k for k in range(h - 1, 0, -1) if not re.match(rf'^{pad}v\d+ = ', lines[k]) or re.match(rf'^{pad}{v} = ', lines[k])), 0)
        q = re.match(rf'^{pad}{v} = (.*);$', lines[k])
        if not q:
            continue
        n = max([int(y) for y in re.findall(r'\bv(\d+)\b', code)]) + 1
        at = next(j for j, y in enumerate(lines) if re.match(rf'^    \w+ {v};$', y))
        lines = (lines[:at] + [f'    int {v};', f'    u32 v{n};'] + lines[at + 1:k] + [f'{pad}v{n} = {q.group(1)};', f'{pad}{v} = (int)(0);'] + lines[k + 1:h]
                 + [pad + 'do {'] + body + step + [f'{pad}    {v} = (int)({v} + 1);', f'{pad}}} while ((u32)(v{n}) != (u32)({v}));'] + lines[e + 1:])
        code = '\n'.join(lines)
    return code


def guarded_fors(code):
    """[code]: the loop GCC rotates, `if (N) { i = 0; p = X; do { ..; p += S; }
    while (N > ++i); }`, as the for loop it was: for (i = 0; i < N; i++) with
    N read each time (or once, into a local) and the stepped pointers
    written as X + i * S (fn_004aa5d8, fn_0042ff94) or left stepping. The
    guard goes, and the else branch that repeats the values after the loop."""
    lines = code.split('\n')
    out = []
    cast = r'\((?:int|u32|u16|u8|void\*|char\*|unk_\w+\*)\)'
    counted = _ctr_loops(code)
    if counted != code:
        lines = counted.split('\n')
    for e, x in enumerate(lines):
        m = re.match(r'^( *)\} while \((.*)\);$', x)
        if not m:
            continue
        pad = m.group(1)
        h = next((k for k in range(e - 1, 0, -1) if lines[k] == pad + 'do {'), None)
        if h is None:
            continue
        cm = re.fullmatch(r'\((int|u32)\)\((v\d+)\) (>|!=|<) \((int|u32)\)\((v\d+)\)', m.group(2))
        if not cm:
            continue
        asg = re.compile(rf'^{pad}    (v\d+) = (.*);$')
        # the increments at the end
        t = e
        tail = {}
        order = []
        while t > h + 1 and (q := asg.match(lines[t - 1])):
            if q.group(1) in tail:
                break
            tail[q.group(1)] = q.group(2)
            order.insert(0, q.group(1))
            t -= 1
        step = {}
        for v, ex in tail.items():
            u = re.sub(cast + '|[()]', '', ex)
            q = re.fullmatch(rf'{v} \+ (-?\d+)', u)
            if q:
                step[v] = int(q.group(1))
        a, b = cm.group(2), cm.group(5)
        i = b if step.get(b) == 1 else a if step.get(a) == 1 else None
        if i is None or (n := a if i == b else b) in step:
            continue
        # the values before the loop
        first = h
        init = {}
        while first > 0 and (q := re.match(rf'^{pad}(v\d+) = (.*);$', lines[first - 1])) and q.group(1) not in init:
            init[q.group(1)] = q.group(2)
            first -= 1
        if re.sub(cast + '|[()]', '', init.get(i, 'x')) != '0' or n not in init:
            continue
        bound = init[n]
        reread = n in tail
        if reread and re.sub(cast + '|[()]', '', tail[n]) != re.sub(cast + '|[()]', '', bound):
            continue
        body = lines[h + 1:t]
        rest = [f'{pad}    {v} = {tail[v]};' for v in order if v not in step and v != n]
        kept_init = [f'{pad}{v} = {init[v]};' for v in init if v not in (i, n)][::-1]
        # the guard around it
        g = first - 1
        guard = g > 0 and re.match(rf'^{pad[4:]}if \(.*\) \{{$', lines[g]) if len(pad) > 4 else None
        head_end, after, shift = first, e + 1, False
        core = re.sub(cast + '|[()]', '', bound)
        if guard and not (re.search(r'(?:!=|>) (?:\(\w+\))?\(?0\)*\) \{$', lines[g]) and core in re.sub(cast + '|[()]', '', lines[g])):
            guard = None                                      # a test of something else stays
        if guard:
            c = next((k for k in range(e + 1, len(lines)) if lines[k].startswith(pad[4:] + '}')), None)
            if c is not None:
                post = lines[e + 1:c]
                stop = c + 1
                ok = True
                if lines[c] == pad[4:] + '} else {':
                    c2 = next((k for k in range(c + 1, len(lines)) if lines[k] == pad[4:] + '}'), None)
                    other = lines[c + 1:c2] if c2 is not None else None
                    names = {q.group(1) for y in post if (q := re.match(r'^ *(v\d+) = ', y))}
                    ok = other is not None and (other == post or all((q := re.match(r'^ *(v\d+) = ', y)) and q.group(1) in names for y in other))
                    stop = (c2 or c) + 1
                if ok:
                    shift = True
        versions = []
        for indexed in (True, False):
            b2, ini2 = list(body) + rest, list(kept_init)
            keep = [v for v in step if v != i]
            if indexed:
                if not keep:
                    continue
                for v in list(keep):
                    if v not in init:
                        continue
                    x0 = init[v]
                    zero = re.sub(cast + '|[()]', '', x0) == '0'
                    expr = f'({i} * {step[v]})' if zero else f'((char*)({x0}) + {i} * {step[v]})'
                    b2 = [re.sub(rf'\b{v}\b', lambda _: expr, y) for y in b2]
                    ini2 = [y for y in ini2 if not y.startswith(f'{pad}{v} = ')]
                    keep.remove(v)
            incs = [f'{pad}    {v} = {tail[v]};' for v in order if v in keep]
            for t1 in dict.fromkeys((cm.group(1), 'u32' if cm.group(1) == 'int' else 'int')):
                for local in ((False, True) if not reread else (False,)):
                    lim = n if local else bound
                    il = ini2 + ([f'{pad}{n} = {bound};'] if local else [])
                    loop = il + [f'{pad}for ({i} = 0; ({t1})({i}) < ({t1})({lim}); {i}++) {{'] + b2 + incs + [pad + '}']
                    if shift:
                        un = [y[4:] for y in loop + post]
                        versions.append('\n'.join(lines[:g] + un + lines[stop:]))
                    versions.append('\n'.join(lines[:first] + loop + lines[e + 1:]))
        for y in versions:                                    # an unsigned counter declared so
            u = re.sub(rf'^    int {i};$', f'    u32 {i};', y, flags=re.M) if f'({i} = 0; (u32)' in y else y
            out += [u, y]
    return list(dict.fromkeys(out))[:32]


def far_moves(code):
    """[code]: any two neighbouring-block simple statements exchanged, and
    any one moved to the start or end of its run."""
    lines = code.split('\n')
    simple = re.compile(r'^( +)(?!return\b|if\b|for\b|while\b|do\b|switch\b|case\b|default\b|goto\b|break\b|continue\b|else\b)[^\s}].*;$')
    decl = re.compile(r'^    [\w ]+\*? \w+(?:\[\d+\])?(?: __attribute__.*)?;$')
    ok = [bool(simple.match(x)) and not decl.match(x) for x in lines]
    out = []
    i = 0
    while i < len(lines):
        j = i
        while j < len(lines) and ok[j]:
            j += 1
        if j - i >= 3:
            for a in range(i, j):
                for t in (i, j - 1):
                    if t != a:
                        n = lines[:]
                        n.insert(t, n.pop(a))
                        out.append('\n'.join(n))
            for a in range(i, j):
                for b in range(a + 2, j):
                    n = lines[:]
                    n[a], n[b] = n[b], n[a]
                    out.append('\n'.join(n))
        i = max(j, i + 1)
    return out


def _regions(decls, tag):
    """[(offset, size, text)] of a lifted struct's members, and its other
    lines, or None when a member's size is unknown."""
    d = next((x for x in decls if re.match(rf'struct {tag} \{{', x)), None)
    if d is None:
        return None
    out = []
    for line in d.split('\n')[1:-1]:
        t = line.strip()
        if not t or t.startswith('char pad_'):
            continue
        m = re.fullmatch(r'([\w ]+?\*?) (f_([0-9a-f]+))(?:\[(\d+)\])?;', t)
        if not m:
            return None
        ty = m.group(1)
        size = 4 if ty.endswith('*') else _AA_SIZE.get(ty)
        if size is None:
            return None
        out.append((int(m.group(3), 16), size * int(m.group(4) or 1), t))
    return d, out


def merged_arrays(decls, code):
    """[(decls, code)]: addr_arrays with all the arrays of one base in one
    struct, together with the members the lift found in it: accesses
    through different structs never conflict for GCC, so it schedules them
    in another order (fn_000cfc70)."""
    out = []
    for nd, text in addr_arrays(decls, code):
        by = {}
        for d in nd:
            m = re.fullmatch(r'struct (aa_\w+) \{ (?:char p0\[(\d+)\]; )?(.*) \};', d)
            if not m or 'struct { char p1[' in d and ' } s;' in d:
                continue
            for b in set(re.findall(rf'\(\({m.group(1)}\*\)\(([^()]*(?:\([^()]*\))?[^()]*)\)\)->', text)):
                by.setdefault(b, []).append((int(m.group(2) or 0), m.group(1), m.group(3), d))
        for b, arrays in by.items():
            mt = re.search(rf'\b(unk_\w+)\* {b}[,)]', text.split('\n', 1)[0]) if re.fullmatch(r'a\d', b) else None
            reg = _regions(nd, mt.group(1)) if mt else (None, [])
            if reg is None or len(arrays) < 2 and not reg[1]:
                continue
            items = [(o, n, t) for o, n, t in reg[1]] + [(o, 0, body) for o, _, body, _ in arrays]
            items.sort()
            name = mt.group(1) if mt else arrays[0][1] + 'm'
            body, at, ok, k = [], 0, True, 0
            names = {}
            for i, (o, n, t) in enumerate(items):
                if o < at:
                    ok = False
                    break
                if o > at:
                    body.append(f'char pad{at}[{o - at}];')
                if n:
                    body.append(t)
                    at = o + n
                    continue
                # an array x[1]...: as long as the room before the next member
                q = re.fullmatch(r'(.*) x\[1\]((?:\[\d+\])*);', t)
                size = _aa_elem(q.group(1)) if q else None
                if not size:
                    ok = False
                    break
                for x in re.findall(r'\d+', q.group(2)):
                    size *= int(x)
                count = max(1, (items[i + 1][0] - o) // size) if i + 1 < len(items) else 1
                body.append(f'{q.group(1)} x{o}[{count}]{q.group(2)};')
                names[o] = f'x{o}'
                at = o + size * count
            if not ok:
                continue
            decl = f'struct {name} {{ ' + ' '.join(body) + ' };'
            v = text
            for o, nm, _, _ in arrays:
                v = v.replace(f'(({nm}*)({b}))->x[', (f'{b}->' if mt else f'(({name}*)({b}))->') + f'{names[o]}[')
            gone = {d for *_, d in arrays} | ({reg[0]} if mt else set())
            last = max((i for i, d in enumerate(nd) if d in gone), default=0)
            nn = [d for i, d in enumerate(nd) if d not in gone and i < last] + [decl] + [d for i, d in enumerate(nd) if d not in gone and i > last]
            out.append((nn, v))
    return out


def _aa_elem(t):
    """The size of an array's element type as addr_arrays writes it."""
    if t in _AA_SIZE:
        return _AA_SIZE[t]
    m = re.fullmatch(r'struct \{ (.*) \}', t)
    if not m:
        return None
    n = 0
    for x in m.group(1).rstrip(';').split(';'):
        q = re.fullmatch(r' ?([\w ]+\*?) \w+(?:\[(\d+)\])?', x)
        if not q or q.group(1) not in _AA_SIZE and q.group(1) != 'char':
            return None
        n += (1 if q.group(1) == 'char' else _AA_SIZE[q.group(1)]) * int(q.group(2) or 1)
    return n


def pointer_records(decls, code):
    """[(decls, code)]: a base plus an index times a record's size written
    as pointer arithmetic on records, &((R*)B)[i] and ((R*)B)[i].f: added
    in 32 bits with the pointer first (fn_00ff1b38, fn_00127530); a
    constant before the records goes to the base, (R*)((char*)B + K)."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    out = []
    nodes = _aa_nodes(code) + _int_addresses(code)
    for whole in (True, False):
        new, edits, k, names = list(decls), [], 0, {}
        for st, en, t, base, k1, terms, k2 in nodes:
            scales = sorted({c for c, _ in terms}, reverse=True)
            if len(scales) != 1 or scales[0] < 2 or t is not None and t not in _AA_SIZE:
                continue
            size = scales[0]
            idx = ' + '.join(x for _, x in terms)
            total = k1 + k2
            if total < 0:
                continue
            before = total - total % size if whole and total >= size else 0
            off = total - before
            if not whole and k1:
                before, off = k1, k2
            if t and off + _AA_SIZE[t] > size:
                continue
            key = (size, off, t)
            if key not in names:
                names[key] = f'pr_{m0.group(1)}_{k}'
                k += 1
                body = (f'char p[{off}]; ' if off else '') + (f'{t} v; ' if t else '')
                used = off + (_AA_SIZE[t] if t else 0)
                body += f'char r[{size - used}]; ' if used < size else ''
                new.append(f'struct {names[key]} {{ {body}}};')
            b = f'(({names[key]}*)((char*)({base}) + {before}))' if before else f'(({names[key]}*)({base}))'
            if t:
                edits.append((st, en, f'({b}[{idx}].v)'))
            elif off:
                edits.append((st, en, f'(void*)((char*)(&{b}[{idx}]) + {off})'))
            else:
                edits.append((st, en, f'(void*)(&{b}[{idx}])' if code.startswith('(void*)', st) or code.startswith('(char*)', st)
                              else f'(int)(&{b}[{idx}])'))
        edits.sort()
        text, end = code, len(code) + 1
        last, keep = -1, []
        for e in edits:
            if e[0] >= last:
                keep.append(e)
                last = e[1]
        for a, b, r in reversed(keep):
            text = text[:a] + r + text[b:]
        if keep:
            # the base moved past a constant is a variable of its own:
            # folded into one expression GCC adds the constant last
            held = text
            for n, m in enumerate(dict.fromkeys(re.findall(r'\(\((pr_\w+)\*\)\((\(char\*\)\(\w+\) \+ \d+)\)\)', text))):
                full = f'(({m[0]}*)({m[1]}))'
                lines = held.split('\n')
                i = next(i for i, x in enumerate(lines) if full in x)
                ind = re.match(r' *', lines[i]).group(0)
                if re.match(r' *(?:for|while|\})', lines[i]):
                    continue
                lines.insert(i, f'{ind}{m[0]}* b{n}_ = ({m[0]}*)({m[1]});')
                held = '\n'.join(lines[:i + 1]) + '\n' + '\n'.join(lines[i + 1:]).replace(full, f'b{n}_')
            if held != text:
                out.append((new, held))
            out.append((new, text))
            first, rest = text.split('\n', 1)
            typed = first
            for n in nodes:
                if re.fullmatch(r'a\d', n[3]):
                    typed = re.sub(rf'\bint {n[3]}\b', f'void* {n[3]}', typed)
            if typed != first:
                out.append((new, typed + '\n' + rest))
    return out


def _int_addresses(code):
    """_aa_nodes' tuples for sums written as integers, (int)(X): a
    parameter or member plus a scaled index, outside any FIELD."""
    out, end = [], -1
    for m in re.finditer(r'\((?:int|void\*|u32)\)\((?=[(\w])', code):
        if m.start() < end:
            continue
        j = _close(code, m.end() - 1)
        text = code[m.end():j - 1] if j else ''
        if not j or ' + ' not in text or re.search(r'\bFIELD\(|\b(?:fn|stub)_|\n', text):
            continue
        n = _aa_parse(text)
        if n is None:
            continue
        c, terms = _aa_linear(text, n)
        terms = _aa_merge(terms)
        bases = [t for k, t in terms if k == 1 and re.fullmatch(r'\(int\)\((?:a\d|[tv]\d+|(?:\(&\w+\)|[atv]\d+)(?:->f_\w+)+)\)', t)]
        rest = [(k, t) for k, t in terms if k > 1]
        if len(bases) == 1 and rest and len(rest) == len(terms) - 1:
            out.append((m.start(), j, None, bases[0][6:-1], c, rest, 0))
            end = j
    return out


def char_globals(decls, code):
    """[(decls, code)]: a global the lift gave a struct declared as a char
    array, its members' addresses g + K and accesses FIELD(T, g, K): the
    address then needs no clrldi (fn_00127168)."""
    out = []
    for d in decls:
        m = re.fullmatch(r'extern (\w+) (g_\w+);', d)
        if not m:
            continue
        tag, g = m.groups()
        reg = _regions(decls, tag)
        if not reg:
            continue
        types = {f'f_{o:x}': (o, t.rsplit(' ', 1)[0]) for o, _, t in reg[1]}
        for t in list(types):
            if '[' in t:
                types.pop(t)
        ok = True

        def ref(x):
            nonlocal ok
            f = x.group(1) or x.group(2)
            if f not in types:
                ok = False
                return x.group(0)
            o, t = types[f]
            return f'({g} + {o})' if x.group(1) else f'(*({t}*)({g} + {o}))'
        v = re.sub(rf'\(&\(&{g}\)->(f_\w+)\)|\(&{g}\)->(f_\w+)', ref, code)
        v = re.sub(rf'\(&{g}\)', g, v)
        if ok and v != code:
            out.append(([f'extern char {g}[];' if x == d else x for x in decls], v))
    return out


def sorted_floats(decls, code):
    """[(decls, code)]: the stores in member order together with zero words
    declared float (or the pointers they may be) and zero bytes bool: the
    three only pay together (fn_003706ac)."""
    import permute as P
    out = []
    for v in P.sorted_stores(code)[:2] + [code]:
        for d in P.float_zeros(decls, v)[:10]:
            out.append((d, v))
            for b in P.bool_fields(d, v)[:1]:
                out.append((b, v))
    return out


def file_arrays(decls, code):
    """[(decls, code)]: a global read only through scaled indexes defined
    in this file as a static array Y bytes into the file's data: GCC keeps
    Y, the array's place after the section anchor, in the displacement,
    where a member array's offset goes to the index (fn_0054bbec,
    fn_00827490). permute.static_arrays for any index and element."""
    out = []
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    nodes = _aa_nodes(code)
    for d in decls:
        m = re.fullmatch(r'extern char (g_\w+)\[\];', d)
        if not m:
            continue
        g = m.group(1)
        mine = [n for n in nodes if n[3] == g and n[2] in _AA_SIZE]
        if not mine or len(mine) != len(re.findall(rf'\b{g}\b', code)):
            continue
        scales = [tuple(sorted({k for k, _ in n[5]}, reverse=True)) for n in mine]
        if len(set(scales)) != 1 or any(a % b for a, b in zip(scales[0], scales[0][1:])):
            continue
        sc = scales[0]
        size = sc[-1]
        low = min(n[4] + n[6] for n in mine)
        start = next((s_ for s_ in range(low, -1, -1) if s_ % min(4, size & -size) == 0
                      and all(((n[4] + n[6] - s_) & ~15) == n[4] and 0 <= n[4] + n[6] - s_ <= size - _AA_SIZE[n[2]] for n in mine)), None)
        if start is None:
            continue
        fields = {}
        if any(fields.setdefault(n[4] + n[6] - start, n[2]) != n[2] for n in mine):
            continue
        body, at = [], 0
        for o in sorted(fields):
            if o < at:
                body = None
                break
            if o > at:
                body.append(f'char q{at}[{o - at}];')
            body.append(f'{fields[o]} f{o};')
            at = o + _AA_SIZE[fields[o]]
        if body is None:
            continue
        if at < size:
            body.append(f'char q{at}[{size - at}];')
        plain = len(fields) == 1 and _AA_SIZE[next(iter(fields.values()))] == size
        elem = next(iter(fields.values())) if plain else f'aa_{m0.group(1)}_e'
        dims = ''.join(f'[{a // b}]' for a, b in zip(sc, sc[1:]))
        new = [x for x in decls if x != d]
        if not plain:
            new.append(f'struct {elem} {{ {" ".join(body)} }};')
        if start:
            new += [f'static char g_pad_{m0.group(1)}[{start}];',
                    f'void* stub_keep_{m0.group(1)}() {{ return g_pad_{m0.group(1)}; }}']
        new.append(f'static {elem} {g}[64]{dims};')
        text = code
        for n in sorted(mine, reverse=True):
            idx = ''.join('[' + ' + '.join(t for k, t in n[5] if k == c) + ']' for c in sc)
            text = text[:n[0]] + f'({g}{idx}' + ('' if plain else f'.f{n[4] + n[6] - start}') + ')' + text[n[1]:]
        out.append((new, text))
    return out


def signed_members(decls, code):
    """[(decls, code)]: a u8 or u16 member always read through a signed
    cast declared signed, the cast dropped (fn_0001a280)."""
    out = []
    both = (list(decls), code)
    for i, d in enumerate(decls):
        for m in re.finditer(r'^    (u8|u16) (f_\w+);$', d, re.M):
            t = {'u8': 'signed char', 'u16': 'short'}[m.group(1)]
            f = m.group(2)
            uses = re.findall(rf'(?:->|\.){f}\b', code)
            cast = re.compile(rf'(?:\(int\)\()?\({t}\)\(((?:[^()]|\([^()]*\))*?(?:->|\.){f})\)')
            if not uses or not cast.search(code):
                continue

            def drop(x):
                return ('(' if x.group(0).startswith('(int)(') else '(') + x.group(1) + ('' if x.group(0).startswith('(int)(') else ')')
            dd = d[:m.start(1)] + t + d[m.end(1):]
            text = cast.sub(drop, code)
            out.append(([dd if k == i else x for k, x in enumerate(decls)], text))
            b = both[0][i].replace(f'    {m.group(1)} {f};', f'    {t} {f};')
            both = ([b if k == i else x for k, x in enumerate(both[0])], cast.sub(drop, both[1]))
    if len(out) > 1:
        out.insert(0, both)
    return out


def direct_copies(code):
    """[code]: temporaries set once and read once written into the reading
    statement, all of them (a member-by-member copy as the source has it,
    fn_0096a99c), also with the stores then in member order, and each alone."""
    lines = code.split('\n')
    temps = {}
    for i, x in enumerate(lines):
        m = re.match(r'^( +)([tv]\d+) = (.*);$', x)
        if m and len(re.findall(rf'\b{m.group(2)}\b', code)) == 3 and re.search(rf'^    .*\b{m.group(2)};$', code, re.M) \
                and not re.search(r'\b(?:fn|stub)_\w+\(|\bvf\d+\(', m.group(3)):
            temps[m.group(2)] = (i, m.group(3))

    def inline(names):
        ls = list(lines)
        for v in sorted(names, key=lambda v: -temps[v][0]):
            i, e = temps[v]
            for k in range(len(ls)):
                if k != i and ls[k] is not None and re.search(rf'\b{v}\b', ls[k]):
                    if re.fullmatch(rf' +[\w ]+\*? ?{v};', ls[k]):
                        ls[k] = None
                    else:
                        ls[k] = re.sub(rf'\b{v}\b', lambda _: f'({e})', ls[k])
            ls[i] = None
        return '\n'.join(x for x in ls if x is not None)
    if not temps:
        return []
    every = inline(temps)
    out = [every, _by_offset(every)]
    if len(temps) > 1:
        out += [inline([v]) for v in list(temps)[:10]]
    return out


def const_members(decls, code):
    """[(decls, code)]: every access at a constant offset from one base
    (FIELD(T, a0 + 131072, 13232)) as a member of one struct: GCC knows
    that they don't overlap (fn_00773fa0)."""
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    acc = {}
    for m in re.finditer(r'\bFIELD\(', code):
        j = _close(code, m.end() - 1)
        args = _top_split(code[m.end():j - 1]) if j else []
        if len(args) != 3 or not re.fullmatch(r'-?\d+', args[2].strip()) or args[0].strip() not in _AA_SIZE:
            continue
        q = re.fullmatch(r'(?:\(char\*\)|\(int\))?\(?(\w+)\)?(?: \+ (\d+))?', args[1].strip())
        if q and not q.group(1).isdigit():
            acc.setdefault(q.group(1), []).append((m.start(), j, args[0].strip(), int(q.group(2) or 0) + int(args[2])))
    out = []
    for base, items in acc.items():
        if len(items) < 2 and items[0][3] < 32768:
            continue
        fields = {}
        if any(fields.setdefault(o, t) != t for *_, t, o in items) or min(fields) < 0:
            continue
        body, at = [], 0
        for o in sorted(fields):
            if o < at:
                body = None
                break
            if o > at:
                body.append(f'char q{at}[{o - at}];')
            body.append(f'{fields[o]} f{o};')
            at = o + _AA_SIZE[fields[o]]
        if body is None:
            continue
        name = f'cm_{m0.group(1)}_{base}'
        text = code
        for st, en, t, o in sorted(items, reverse=True):
            text = text[:st] + f'(({name}*)({base}))->f{o}' + text[en:]
        new = list(decls) + [f'struct {name} {{ {" ".join(body)} }};']
        first, rest = text.split('\n', 1)
        typed = re.sub(rf'\b(?:int|u32|void\*|char\*) {base}\b', f'{name}* {base}', first)
        if typed != first:
            out.append((new, typed + '\n' + rest.replace(f'(({name}*)({base}))->', f'{base}->')))
        out.append((new, text))
    return out


def all_orders(code):
    """[code]: every order of a run of four to six simple statements that
    keeps each variable set before it is read."""
    from itertools import permutations
    lines = code.split('\n')
    simple = re.compile(r'^( +)(?!return\b|if\b|for\b|while\b|do\b|switch\b|case\b|default\b|goto\b|break\b|continue\b|else\b)[^\s}].*;$')
    decl = re.compile(r'^    [\w ]+\*? \w+(?:\[\d+\])?(?: __attribute__.*)?;$')
    ok = [bool(simple.match(x)) and not decl.match(x) and not re.search(r'\b(?:fn|stub)_\w+\(', x) for x in lines]
    out, i = [], 0
    while i < len(lines):
        j = i
        while j < len(lines) and ok[j]:
            j += 1
        if 4 <= j - i <= 6:
            run = lines[i:j]
            sets = [re.match(r'\s*([tv]\d+) = ', x) for x in run]
            needs = [{k for k, s_ in enumerate(sets) if s_ and k != n and re.search(rf'\b{s_.group(1)}\b', run[n])} for n in range(len(run))]
            for p in permutations(range(len(run))):
                at = {n: q for q, n in enumerate(p)}
                if all((at[k] < at[n]) == (k < n) for n in range(len(run)) for k in needs[n]):
                    out.append('\n'.join(lines[:i] + [run[n] for n in p] + lines[j:]))
        i = max(j, i + 1)
    return out


def volatile_counts(decls, code):
    """[(decls, code)]: a member incremented or decremented through a
    volatile reference whose result is read again: a reference count's
    `int add() { return ++n; }` (fn_000c4990: lwz; addi; stw; lwz)."""
    out = []
    for m in re.finditer(r'^( +)(\S.*?) = \(u32\)\(\2 \+ (-?1)\);$', code, re.M):
        op = '++' if m.group(3) == '1' else '--'
        out.append(code[:m.start()] + f'{m.group(1)}wkc2_count{"_up" if op == "++" else "_down"}(&{m.group(2)});' + code[m.end():])
    if not out:
        return []
    helper = ['static inline int wkc2_count_up(volatile u32* n) { return ++*n; }',
              'static inline int wkc2_count_down(volatile u32* n) { return --*n; }']
    return [(list(decls) + [h for h in helper if h.split('(')[0].split()[-1] in v], v) for v in out]


def _by_offset(code):
    """Each run of stores to members of one object in member order."""
    lines = code.split('\n')
    i = 0
    while i < len(lines):
        m = re.match(r'^( +\S.*?->)f_?(\w+)(?:\.\w+)? = ', lines[i])
        j = i
        run = []
        while m and j < len(lines):
            k = re.match(r'^( +\S.*?->)f_?(\w+)(?:\.\w+)? = ', lines[j])
            if not k or k.group(1) != m.group(1) or not re.fullmatch(r'[0-9a-f]+', k.group(2)):
                break
            run.append((int(k.group(2), 16), lines[j]))
            j += 1
        if len(run) > 1:
            lines[i:j] = [x for _, x in sorted(run, key=lambda r: r[0])]
        i = max(j, i + 1)
    return '\n'.join(lines)


def _members(d):
    """(tag, {offset: member line}) of a struct declaration, else None."""
    m = re.match(r'struct (\w+) \{\n', d)
    if not m or 'virtual' in d or 'union' in d:
        return None
    out = {}
    for line in d.split('\n')[1:-1]:
        t = line.strip()
        if not t or re.match(r'char pad_', t):
            continue
        q = re.fullmatch(r'([\w ]+?\*?) f_([0-9a-f]+)(?:\[(\d+)\])?;', t)
        if not q or not (q.group(1).endswith('*') or q.group(1) in _AA_SIZE):
            return None
        out[int(q.group(2), 16)] = (q.group(1), int(q.group(3) or 1), t)
    return m.group(1), out


def same_structs(decls, code):
    """[(decls, code)]: two lifted structs with members that agree made one:
    stores through one object then may change the other, so GCC keeps their
    order (fn_0096a99c, a copy of an object to another of its class)."""
    tags = [(i, *t) for i, t in ((i, _members(d)) for i, d in enumerate(decls)) if t and re.search(rf'\b{t[0]}\b', code)]
    out = []
    for x in range(len(tags)):
        for y in range(x + 1, len(tags)):
            (i, a, fa), (j, b, fb) = tags[x], tags[y]
            both, ok = dict(fa), True
            for o, v in fb.items():
                if both.setdefault(o, v)[:2] != v[:2]:
                    ok = False
            body, at = [], 0
            for o in sorted(both):
                t, n, line = both[o]
                if o < at:
                    ok = False
                    break
                if o > at:
                    body.append(f'    char pad_{at:x}[{o - at}];')
                body.append('    ' + line)
                at = o + n * (4 if t.endswith('*') else _AA_SIZE[t])
            if not ok or not body:
                continue
            d = f'struct {a} {{\n' + '\n'.join(body) + '\n};'
            new = [d if k == i else x_ for k, x_ in enumerate(decls) if k != j]
            sub = lambda s_: re.sub(rf'\b{b}\b', a, s_)
            new = list(dict.fromkeys(sub(z) for z in new))
            if j < i:                            # declared before its first use by value
                new.remove(sub(d))
                new.insert(j, sub(d))
            out.append((new, sub(code)))
            if len(out) >= 8:
                return out
    return out


def member_types(decls, code):
    """[(decls, code)]: one u32 or void* member declared as a pointer, an
    int or, when only ever set to 0, a float: the type decides which other
    accesses it may overlap (fn_00b45828: the cursor is a pointer, so
    storing through it moves past storing it)."""
    out = []
    for i, d in enumerate(decls):
        for m in re.finditer(r'^    (u32|void\*|int|float) (f_\w+);$', d, re.M):
            f = m.group(2)
            if not re.search(rf'(?:->|\.){f}\b', code):
                continue
            stores = re.findall(rf'(?:->|\.){f} = ([^\n]*);', code)
            uses = len(re.findall(rf'(?:->|\.){f}\b', code))
            zero = stores and len(stores) == uses and all(re.fullmatch(r'\((?:u32|int|void\*)\)\(0\)|0\.0f', s_) for s_ in stores)
            for t in ('void*', 'u32', 'float'):
                if t == m.group(1) or t == 'float' and not zero or m.group(1) == 'float' and not zero:
                    continue
                dd = d[:m.start(1)] + t + d[m.end(1):]
                if t == 'float':
                    text = re.sub(rf'((?:->|\.){f} = )[^\n]*;', r'\g<1>0.0f;', code)
                elif m.group(1) == 'float':
                    text = re.sub(rf'((?:->|\.){f} = )[^\n]*;', rf'\g<1>({t})(0);', code)
                else:
                    text = re.sub(rf'((?:->|\.){f} = )\((?:u32|int|void\*)\)\(', rf'\g<1>({t})(', code)
                out.append(([dd if k == i else x for k, x in enumerate(decls)], text))
    return out


def lead_args(decls, code, calls):
    """[(decls, code, calls)]: the function's own first parameter passed on
    as the first argument of a callee the lift gives only floats: it is in
    r3 already and the callee ignores it (fn_00c2ca58: mr r9,r3)."""
    from lift import _call_spans, callee_name
    head = code.split('\n', 1)[0]
    m = re.search(r'\((\w+\*?) a0[,)]', head)
    if not m:
        return []
    ptr = m.group(1).endswith('*')
    out = []
    for key, (rtype, types, local) in calls.items():
        if not types or types[0] not in ('float', 'double'):
            continue
        name = callee_name(key, local)
        spans = _call_spans(code, name)
        if not spans:
            continue
        text = code
        for s_, e, a in reversed(spans):
            text = text[:s_] + f'{name}({", ".join(["(void*)(a0)" if ptr else "(int)(a0)"] + list(a))})' + text[e:]
        k = dict(calls)
        k[key] = (rtype, ('void*' if ptr else 'int',) + tuple(types), local)
        out.append((decls, text, k))
    return out


def sub_temps(code):
    """[code]: one parenthesised arithmetic subexpression computed first
    into a variable: GCC schedules it from there (fn_00048820)."""
    lines = code.split('\n')
    out = []
    for i, x in enumerate(lines):
        if not re.match(r' +(?:return|if|[^\s=]+(?: \+ \d+\))?.* =) ', x) or i == 0 or re.match(r' *(?:for|while|\})', x):
            continue
        start = x.find(' = ') + 3 if re.match(r' +(?!return|if)', x) and ' = ' in x else 0
        for m in re.finditer(r'\(', x):
            if m.start() < start:
                continue
            j = _close(x, m.start())
            if not j or j - m.start() < 8:
                continue
            e = x[m.start():j]
            inner = e[1:-1]
            if not re.search(r' (?:[-+*/%&|^]|<<|>>) ', inner) or re.search(r'\b(?:fn|stub)_|\bvf\d', inner) or inner.count('(') != inner.count(')'):
                continue
            if re.match(r'(?:if|return) \(', x.strip()) and m.start() == len(x) - len(x.lstrip()) + 3:
                continue
            before = x[:m.start()].rstrip()
            if re.search(r'\w$', before) and not before.endswith('return'):
                continue                         # a call's arguments
            ind = re.match(r' *', x).group(0)
            n = _fresh(code)
            out.append('\n'.join(lines[:i] + [f'{ind}__typeof__({e}) {n} = {e};', x[:m.start()] + n + x[j:]] + lines[i + 1:]))
            if len(out) >= 16:
                return out
    return out


def u32_modulos(code):
    """[code]: X - (X / Y) * Y in u32 as X % Y (fn_0002eb0c)."""
    pat = re.compile(r'\(int\)\((?P<x>\(int\)\(\w+\)) - \(int\)\(\(int\)\((?P<n>\(u32\)\(\w+\)) / (?P<d>\(u32\)\(\w+\))\) \* \(int\)\(\w+\)\)\)')
    new = pat.sub(lambda m: f'(int)({m.group("n")} % {m.group("d")})', code)
    return [new] if new != code else []


def copy_structs(decls, code):
    """[(decls, code)]: a run of stores that copies members of one object to
    another place at the same distances, the destination written through the
    source's struct: GCC then keeps load and store in turn (fn_00572e44,
    fn_000cd234: every component through f0)."""
    lines = code.split('\n')
    tags = {}
    for m in re.finditer(r'\b(unk_\w+|fm_\w+|cm_\w+)\* (\w+)[,;)]', code):
        tags[m.group(2)] = m.group(1)
    out = []
    rows = []
    for i, x in enumerate(lines):
        m = re.match(r'^ +FIELD\((\w+), (.*), (\d+)\) = (?:\(\w+\)\()?(\w+)->f_([0-9a-f]+)\)?;$', x)
        if m and m.group(4) in tags:
            rows.append((i, m.group(2), int(m.group(3)), m.group(4), int(m.group(5), 16), m.group(1)))
        m = re.match(r'^ +(\w+)->f_([0-9a-f]+) = (?:\(\w+\)\()?(\w+)->f_([0-9a-f]+)\)?;$', x)
        if m and m.group(3) in tags and m.group(1) in tags and tags[m.group(1)] != tags[m.group(3)]:
            rows.append((i, f'(char*){m.group(1)}', int(m.group(2), 16), m.group(3), int(m.group(4), 16), None))
    groups = {}
    for r in rows:
        groups.setdefault((r[1], r[3], r[2] - r[4]), []).append(r)
    ls, n = list(lines), 0
    for (base, src, delta), rs in groups.items():
        if len(rs) < 2:
            continue
        for i, _, _, _, o, _ in rs:
            ind = re.match(r' *', lines[i]).group(0)
            at = f'{base} {"+" if delta > 0 else "-"} {abs(delta)}' if delta else base
            ls[i] = f'{ind}(({tags[src]}*)({at}))->f_{o:x} = {src}->f_{o:x};'
            n += 1
    if n:
        v = '\n'.join(ls)
        out += [(decls, v), (decls, _by_offset(v))]
    return out


_ROLL_TOKEN = re.compile(r'(?:->|\.)f_[0-9a-f]+|\b\d+\b(?!\.)')


def _roll_types(decls, code):
    """{pointer name: {offset: type}} of the lifted structs' variables."""
    tags = dict(t for t in map(_members, decls) if t)
    out = {}
    for tag, name in re.findall(r'\b(\w+)\* (\w+)(?=[;,)])', code):
        if tag in tags:
            out[name] = {off: m[0] for off, m in tags[tag].items()}
    return out


def _roll_line(lines, var, types):
    """One line for lines[n], n = var: equal but for numbers in arithmetic
    progression. None if they are not."""
    parts = [_ROLL_TOKEN.split(x) for x in lines]
    if any(p != parts[0] for p in parts[1:]):
        return None
    toks = [_ROLL_TOKEN.findall(x) for x in lines]
    out, rolled = parts[0][0], False
    for k in range(len(toks[0])):
        col = [t[k] for t in toks]
        if len(set(col)) == 1:
            out += col[0] + parts[0][k + 1]
            continue
        member = col[0][0] in '-.'
        if member != (not col[0][0].isdigit()) or any(c.split('f_')[0] != col[0].split('f_')[0] for c in col if member):
            return None
        vals = [int(c.split('f_')[1], 16) if member else int(c) for c in col]
        step = vals[1] - vals[0]
        if any(b - a != step for a, b in zip(vals, vals[1:])):
            return None
        rolled = True
        if member:
            m = re.search(r'\b(\w+)$', out)
            if col[0].startswith('.') or not m or m.group(1) not in types:
                return None
            fields = types[m.group(1)]
            ty = {fields.get(v) for v in vals}
            if len(ty) != 1 or None in ty:
                return None
            ty, name = ty.pop(), m.group(1)
            size = 4 if ty.endswith('*') else _AA_SIZE[ty]
            out = out[:m.start()]
            if out.endswith('&'):
                return None
            out += (f'(({ty}*)((char*){name} + {vals[0]}))[{var}{"" if step == size else f" * {step // size}"}]'
                    if step % size == 0 else f'FIELD({ty}, (char*){name} + {var} * {step}, {vals[0]})')
        else:
            by = var if step == 1 else f'{var} * {step}' if step > 0 else f'{var} * ({step})'
            out += f'({by})' if vals[0] == 0 else f'({vals[0]} + {by})'
        out += parts[0][k + 1]
    return out if rolled else None


def reroll_loops(decls, code):
    """[code] with statements that repeat with numbers in arithmetic
    progression written as the loop GCC unrolled: it computes the addresses
    in front of a branch then (fn_0039accc, s->x[n][i] = v for n < 3)."""
    lines = code.split('\n')
    types = _roll_types(decls, code)
    simple = [bool(re.match(r'^ +[^ {}].*;$', x)) and not re.match(r'^ +(?:return|break|continue|goto|[\w ]+\*? \w+;)', x) for x in lines]
    found = []
    for i in range(1, len(lines)):
        for size in (1, 2, 3, 4):
            blocks = 1
            var = f'n{i}'
            while all(simple[i:i + size * (blocks + 1)]) and i + size * (blocks + 1) <= len(lines) and blocks < 16:
                got = [_roll_line([lines[i + j + size * b] for b in range(blocks + 1)], var, types)
                       or (lines[i + j] if len({lines[i + j + size * b] for b in range(blocks + 1)}) == 1 else None)
                       for j in range(size)]
                if any(g is None for g in got):
                    break
                blocks += 1
            if blocks < 2:
                continue
            body = [_roll_line([lines[i + j + size * b] for b in range(blocks)], var, types) or lines[i + j] for j in range(size)]
            if body == lines[i:i + size]:
                continue
            pad = re.match(' *', lines[i]).group(0)
            found.append((size * blocks, i, [f'{pad}for (int {var} = 0; {var} < {blocks}; {var}++) {{',
                                             *('    ' + b for b in body), pad + '}']))
    out = []
    for n, i, new in sorted(found, key=lambda f: -f[0])[:12]:
        out.append('\n'.join(lines[:i] + new + lines[i + n:]))
    # every place at once, the longest first
    taken, rest = set(), []
    for n, i, new in sorted(found, key=lambda f: -f[0]):
        if not taken & set(range(i, i + n)):
            taken |= set(range(i, i + n))
            rest.append((n, i, new))
    if len(rest) > 1:
        y = lines[:]
        for n, i, new in sorted(rest, key=lambda f: -f[1]):
            y[i:i + n] = new
        out.insert(0, '\n'.join(y))
    return out


def guard_loops(code):
    """[code] with a counted loop's bound tested before the loop's variables
    are set: `if (n == 0) return R;` in front (R what follows the loop), or
    the loop inside `if (n != 0)` (fn_0001416c)."""
    lines = code.split('\n')
    out = []
    for i, x in enumerate(lines):
        m = re.match(r'^( *)for \((v\d+) = 0; (\(u32\)|\(int\))?\(?\2\)? < (.+); \2\+\+\) \{$', x)
        if not m or re.fullmatch(r'\(?\d+\)?', m.group(4).replace('(int)', '').replace('(u32)', '')):
            continue
        pad, bound = m.group(1), m.group(4)
        try:
            end = next(k for k in range(i + 1, len(lines)) if lines[k] == pad + '}')
        except StopIteration:
            continue
        inside = '\n'.join(lines[i:end])
        top = i
        while top > 1 and (q := re.match(r'^ +(v\d+) = .*;$', lines[top - 1])) and re.search(rf'\b{q.group(1)}\b', inside) \
                and q.group(1) not in bound:
            top -= 1
        zero = '==' if '(u32)' in (m.group(3) or '') + bound else '<='
        for op in dict.fromkeys((zero, '==')):
            test = f'(int)({bound}) {op} 0'
            nxt = lines[end + 1] if end + 1 < len(lines) else ''
            ret = nxt.strip() if nxt.startswith(pad + 'return') else 'return;' if nxt == '}' else None
            if ret:
                out.append('\n'.join(lines[:top] + [f'{pad}if ({test}) {{', f'{pad}    {ret}', pad + '}'] + lines[top:]))
            body = ['    ' + y for y in lines[top:end + 1]]
            test = f'(int)({bound}) {"!=" if op == "==" else ">"} 0'
            out.append('\n'.join(lines[:top] + [f'{pad}if ({test}) {{'] + body + [pad + '}'] + lines[end + 1:]))
    return out


def local_tables(decls, code):
    """[(decls, code)]: a local struct filled word by word from a constant
    and read by index, as a local array copied whole (fn_005cd418,
    `float l[8] = {...}; return l[i];`)."""
    m = re.search(r'^    (unk_\w+_l) l;$', code, re.M) or re.search(r'^    (char) l\[(\d+)\] __attribute__\(\(aligned\(8\)\)\);$', code, re.M)
    uses = re.findall(r'FIELD\((\w+\*?), \(char\*\)&l \+ ', code)
    if not m or not uses or len(set(uses)) != 1:
        return []
    ty = uses[0]
    size = _AA_SIZE.get(ty)
    d = next((d for d in decls if d.startswith(f'struct {m.group(1)} {{')), None)
    if size is None or d is None:
        return []
    fields = _members(d)
    if fields is None or not fields[1]:
        return []
    last = max(fields[1])
    total = last + _AA_SIZE.get(fields[1][last][0], 4)
    tag = 'lt_' + m.group(1)[4:]
    lines, copies = code.split('\n'), {}
    for k, x in enumerate(lines):
        q = re.match(r'^    l\.f_([0-9a-f]+) = \([\w*]+\)\((.*)->f_([0-9a-f]+)\);$', x)
        if q:
            copies[int(q.group(1), 16)] = (k, q.group(2), int(q.group(3), 16))
    if len(copies) != len(fields[1]) or len({(b, s - o) for o, (_, b, s) in copies.items()}) != 1:
        return []
    base, delta = next(iter({(b, s - o) for o, (_, b, s) in copies.items()}))
    first = min(k for k, *_ in copies.values())
    drop = {k for k, *_ in copies.values()}
    src = f'(char*){base} + {delta}' if delta else base
    lines[first] = f'    l = *({tag}*)({src});'
    text = '\n'.join(x for k, x in enumerate(lines) if k == first or k not in drop)
    text = text.replace(f'    {m.group(0).strip()}', f'    {tag} l;', 1)
    decl = f'struct {tag} {{ {ty} x[{total // size}]; }};'
    out = []

    def access(t):
        def rep(q):
            off = int(q.group('off'))
            if off % size:
                return q.group(0)
            idx = q.group('i')
            s = re.fullmatch(r'\(int\)\(\(u32\)\((.*)\) << (\d+)\)', idx)
            w = re.fullmatch(r'\(unsigned long long\)\((.*)\) << (\d+)', idx)
            s = s or w
            if s and 1 << int(s.group(2)) == size:
                idx = f'(int)({s.group(1)})'
            elif size != 1:
                return q.group(0)
            return f'l.x[{idx}{f" + {off // size}" if off else ""}]'
        return re.sub(rf'FIELD\({re.escape(ty)}, \(char\*\)&l \+ \(int\)\((?P<i>.*?)\), (?P<off>\d+)\)', rep, t)
    out.append((decls + [decl], access(text)))
    # initialized where it is declared
    if out[0][1].index(f'    l = *({tag}*)') > 0:
        y = out[0][1].split('\n')
        k = next(i for i, x in enumerate(y) if x.startswith(f'    l = *({tag}*)'))
        init = y.pop(k).strip()[4:-1]
        k = y.index(f'    {tag} l;')
        y[k] = f'    {tag} l = {init};'
        out.append((decls + [decl], '\n'.join(y)))
    return out


def rerolled_arrays(decls, code):
    """[(decls, code)]: reroll_loops, alone and with its accesses written as
    member arrays (either step alone looks worse than the start)."""
    out = []
    for c in reroll_loops(decls, code)[:4]:
        out.append((decls, c))
        out += addr_arrays(decls, c)[:3] + merged_arrays(decls, c)[:3]
    from permute import voided
    for d, c in out[:]:
        for v in filter(None, [voided(c)]):
            out += [(d, v)] + addr_arrays(d, v)[:1] + merged_arrays(d, v)[:1]
    return out


def record_walks(decls, code):
    """[(decls, code)]: a variable stepped by the size of a record and only
    read through or returned, declared as a pointer to that record
    (fn_0001416c: `R* r; ... r->id ... r++`)."""
    out, nd, text = [], list(decls), code
    m0 = re.search(r'\bfn_([0-9a-f]{8})\(', code.split('\n', 1)[0])
    if not m0:
        return []
    for ty, v in re.findall(r'^    (void\*|char\*|u32|int) (v\d+);$', code, re.M):
        steps = {int(s) for s in re.findall(rf'^ +{v} = \([\w*]+\)\((?:\(char\*\))?{v} \+ (\d+)\);$', code, re.M)}
        if len(steps) != 1:
            continue
        step = steps.pop()
        fields = {}
        for t, off in re.findall(rf'FIELD\(([\w ]+\*?), {v}, (\d+)\)', code):
            if fields.setdefault(int(off), t) != t:
                fields = None
                break
        if not fields or step < 2 or any(t not in _AA_SIZE and not t.endswith('*') for t in fields.values()):
            continue
        size = {o: _AA_SIZE.get(t, 4) for o, t in fields.items()}
        spans = sorted(size.items())
        if any(a + n > b for (a, n), (b, _) in zip(spans, spans[1:])) or spans[-1][0] + spans[-1][1] > step \
                or any(o % n for o, n in spans):
            continue
        tag = f'rw_{m0.group(1)}_{v}'
        body, at = [], 0
        for o, n in spans:
            if o > at:
                body.append(f'char q{at}[{o - at}];')
            body.append(f'{fields[o]} r{o};')
            at = o + n
        if step > at:
            body.append(f'char q{at}[{step - at}];')
        if max(size.values()) > 1 and step % max(size.values()):
            continue
        t = text.replace(f'    {ty} {v};\n', f'    {tag}* {v};\n', 1)
        t = re.sub(rf'^( +){v} = \([\w*]+\)\((?:\(char\*\))?{v} \+ {step}\);$', rf'\1{v}++;', t, flags=re.M)
        t = re.sub(rf'FIELD\([\w ]+\*?, {v}, (\d+)\)', rf'{v}->r\1', t)
        t = re.sub(rf'^( +){v} = \([\w*]+\)\((.*)\);$', rf'\1{v} = ({tag}*)(\2);', t, flags=re.M)
        nd = nd + [f'struct {tag} {{ {" ".join(body)} }};']
        text = t
        out.append((nd, text))
        if t.startswith('void* fn_') and f'return (void*)({v});' in t:      # returned as what it is
            t = re.sub(r'^( +)return \(void\*\)\((.*)\);$', rf'\1return ({tag}*)(\2);', t, flags=re.M)
            out.append((nd, tag + t[4:]))
    return out[::-1]


def early_temps(code):
    same = re.sub(r'\(\(u32\)\((a\d+(?: \+ -?\d+)?)\) & (0xffff|0xff)\)',
                  lambda m: f'({"u8" if m.group(2) == "0xff" else "u16"})({m.group(1)})', code)
    return ([] if same == code else _early_temps(same)) + _early_temps(code)


def _early_temps(code):
    """[code]: a narrowed parameter expression used on several paths,
    (u8)(a1 + -1), computed once at the top (fn_0039accc)."""
    lines = code.split('\n')
    head = lines[0]
    params = set(re.findall(r'\b(a\d+)(?=[,)])', head))
    exprs = {}
    for m in re.finditer(r'\((u8|u16|int|short|signed char)\)\(', code):
        j = _close(code, m.end() - 1)
        if not j:
            continue
        e = code[m.start():j]
        names = set(re.findall(r'\b[A-Za-z_]\w*\b', e)) - _AA_TYPE
        if names and names <= params and (m.group(1) != 'int' or re.search(r'[-+*&]|<<|>>', e)):
            exprs.setdefault((m.group(1), e), []).append(m.start())
    top = 1
    while top < len(lines) and re.match(r'^    [\w ]+\*? \w+(?:\[\d+\])?;$', lines[top]):
        top += 1
    many = [(t, e) for (t, e), at in exprs.items() if len(at) > 1]
    if not many:
        return []
    out = []
    small = [(t, e) for t, e in many if t in ('u8', 'u16') and not re.search(r'\((?:u8|u16)\)\(', e[4:])]
    sets = ([small] if small and small != many else []) + [many] + ([[x] for x in many[:6]] if len(many) > 1 else [])
    for use in sets:
        body, decl, n = '\n'.join(lines[top:]), [], int(_fresh(code)[1:-1])
        for t, e in sorted(use, key=lambda x: -len(x[1])):
            if body.count(e) < 2:
                continue
            body = body.replace(e, f'c{n}_')
            decl.append(f'    {t} c{n}_ = {e};')
            n += 1
        if decl:
            out.append('\n'.join(lines[:top] + decl + [body]))
    return out


_GCM_CALL = re.compile(r'^    (t\d+) = \(\(int \(\*\)\(void\*, int\)\)\(FIELD\(u32, (.+), 12\)\)\)'
                       r'\(\(void\*\)\((\w+)\), \(int\)\((\d+)\)\);$')


def gcm_reserve(decls, code):
    for a, b in re.findall(r'^ +(v\d+) = \(void\*\)\((v\d+)\);$', code, re.M):      # one pointer under two names
        if len(re.findall(rf'^ +{a} = ', code, re.M)) == 1 and len(re.findall(rf'^ +{b} = ', code, re.M)) == 1:
            code = re.sub(rf'^ +{a} = .*\n|^    [\w*]+ {a};\n', '', code, flags=re.M)
            code = re.sub(rf'\b{a}\b', b, code)
    out = _gcm_reserve(decls, code)
    # Members read through pointers, not words turned into pointers (no clrldi).
    more = [(d, y) for d, x in out if (y := re.sub(r'\bFIELD\((\w[\w ]*\*?), FIELD\(u32, ', r'FIELD(\1, FIELD(char*, ', x)) != x]
    return more + out


def _gcm_reserve(decls, code):
    """[(decls, code)]: libgcm's inline command functions (fn_00b816a8, 180
    functions use them): room for n words is made in the command buffer by
    its callback, the words are written, then the buffer's end moves on.

        if (c->cur + n > c->end) { if (c->cb(c, n) != 0) return; }
        u32* p = c->cur; p[0] = ...; p[1] = ...; c->cur = p + n;

    The lift has everything behind the test twice (GCC shares it)."""
    lines = code.split('\n')
    at = next((k for k, x in enumerate(lines) if _GCM_CALL.match(x)), None)
    if at is None or at + 4 > len(lines):
        return []
    t, _, ctx, n = _GCM_CALL.match(lines[at]).groups()
    n = int(n)
    if not re.fullmatch(rf'    if \(\(int\)\({t}\) != \(int\)\(0\)\) \{{', lines[at + 1]) or lines[at + 3] != '    }':
        return []
    top = next((k for k, x in enumerate(lines[:at]) if re.match(rf'^    if \(\(u32\)\(FIELD\(u32, .+, 8\) \+ {4 * n}\) <= \(u32\)\(FIELD\(u32, .+, 4\)\)\) \{{$', x)), None)
    if top is None:
        return []
    end = next((k for k in range(top + 1, at) if lines[k] == '    }'), None)
    if end is None:
        return []
    tail = lines[at + 4:]
    if not tail or tail[-1] != '}':
        return []
    tail = tail[:-1]
    if tail and re.match(r'^    return\b', tail[-1]):
        tail = tail[:-1]
    if any(re.search(r'\breturn\b', x) or re.search(rf'\b{t}\b', x) for x in tail):
        return []
    holds = lines[end + 1:at]
    # The buffer's pointer, the words and its new value.
    ptr, words, rest, more = None, {}, [], {}
    for x in tail:
        m = re.fullmatch(rf'    (v\d+) = \([\w*]+\)\(FIELD\(u32, {ctx}, 8\)\);', x)
        if m and ptr is None:
            ptr = m.group(1)
            continue
        if re.fullmatch(rf'    FIELD\([\w*]+, {ctx}, 8\) = .* \+ {4 * n}\);', x):
            continue
        m = re.fullmatch(rf'    (v\d+) = \([\w*]+\)\(\(char\*\)FIELD\(u32, {ctx}, 8\) \+ (\d+)\);', x)
        if m:                                          # the next command's words
            more[m.group(1)] = int(m.group(2))
            continue
        m = re.fullmatch(rf'    FIELD\(void\*, {ctx}, 8\) = \(void\*\)\((.*)\);', x)
        if m and sum(map(int, re.findall(r' \+ (\d+)', m.group(1)))) == 4 * n:
            continue
        m = re.fullmatch(r'    FIELD\((\w[\w ]*\*?), (v\d+), (\d+)\) = (.*);', x)
        if m and m.group(2) in more and ptr:
            words[more[m.group(2)] + int(m.group(3))] = (m.group(1), m.group(4))
        elif m and m.group(2) == ptr:
            words[int(m.group(3))] = (m.group(1), m.group(4))
        else:
            rest.append(x)
    if ptr is None or not words or any(o % 4 or o >= 4 * n for o in words) or any(re.search(rf'\b{ptr}\b', x) for x in rest):
        return []
    # Floats stored as words: through a union (l) in the lift, a helper here.
    bits = False
    todo, rest, val, at_l = rest, [], {}, None
    order_l = []
    for x in tail:                                     # in the lift's order: writes and reads of the slot
        m = re.fullmatch(r'    l\.(f_[0-9a-f]+)(?:\.v_float)? = (.*);', x)
        if m:
            at_l = val[m.group(1)] = m.group(2)
            order_l.append(x)
            continue
        m = re.fullmatch(r'    (v\d+) = \(u32\)\((l\.(f_[0-9a-f]+)(?:\.v_u32)?|FIELD\(u32, &l, (\d+)\))\);', x)
        if m and m.group(3) in val:
            val[m.group(1)] = val[m.group(3)]
            order_l.append(x)
    if val and all(x in order_l or not re.search(r'\bl\b', x) for x in todo):
        for x in todo:
            if x not in order_l:
                rest.append(x)
        for o, (ty, v) in list(words.items()):
            m = re.fullmatch(r'\(u32\)\((?:(v\d+)|l\.(f_[0-9a-f]+)(?:\.v_u32)?)\)', v)
            if m and (m.group(1) or m.group(2)) in val:
                words[o] = (ty, f'gcm_bits({val[m.group(1) or m.group(2)]})')
                bits = True
        lines = [x for x in lines if not bits or not re.fullmatch(r'    \w+ l;', x)]
        if bits:
            at = next(k for k, x in enumerate(lines) if _GCM_CALL.match(x))
            top -= 1
    else:
        rest = todo
    head = lines[:top]
    first = re.sub(r'^\S.*? (fn_[0-9a-f]{8}\()', r'void \1', head[0], count=1)
    used = '\n'.join(holds + rest + [v for _, v in words.values()] + head[1:])
    keep = [x for x in head[1:] if not (m := re.fullmatch(r'    [\w ]+\*? ([tv]\d+);', x))
            or len(re.findall(rf'\b{m.group(1)}\b', used)) > 1]
    decl = ['struct gcm_ctx { u32* begin; u32* end; u32* cur; int (*cb)(gcm_ctx*, u32); };']
    if bits:
        decl.append('union gcm_word { float f; u32 u; };')
        decl.append('static inline u32 gcm_bits(float x) { gcm_word w; w.f = x; return w.u; }')
    nd = [d for d in decls if not d.startswith('struct gcm_ctx')] + decl
    c = [f'    gcm_ctx* c_ = (gcm_ctx*)({ctx});']
    heads = [(first, keep, holds + c)]
    if ctx[0] == 'a':                                  # the parameter is the context
        h = re.sub(rf'[\w ]+\*? {ctx}(?=[,)])', f'gcm_ctx* {ctx}' if f'({ctx[0]}' in first else f' gcm_ctx* {ctx}', first)
        h = re.sub(r'\( +', '(', re.sub(r'(?<=[(,])[\w *]*gcm_ctx\*', ' gcm_ctx*', h))
        body_ = [re.sub(rf'\b{ctx}\b', f'(void*){ctx}', x) for x in holds]
        heads.insert(0, (h, keep, body_ + [f'    gcm_ctx* c_ = {ctx};']))
    else:                                              # read as a pointer to it: no clrldi
        k = next((k for k, x in enumerate(holds) if x.startswith(f'    {ctx} = ')), None)
        m = k is not None and re.fullmatch(rf'    {ctx} = \([\w*]+\)\((.*)\);', holds[k])
        if m and not any(re.search(rf'\b{ctx}\b', x) for x in rest + holds[k + 1:] + [v for _, v in words.values()]) \
                and re.search(r'(?:->f_[0-9a-f]+|FIELD\(u32, .*\))$', m.group(1)):
            kept = [x for x in keep if not re.fullmatch(rf'    [\w*]+ {ctx};', x)]
            mine = f'    gcm_ctx* c_ = *(gcm_ctx**)&({m.group(1)});'
            heads.insert(0, (first, kept, [mine] + holds[:k] + holds[k + 1:]))
            heads.insert(1, (first, kept, holds[:k] + [mine] + holds[k + 1:]))
    room = [f'    if (c_->cur + {n} > c_->end) {{', f'        if (c_->cb(c_, {n}) != 0) {{', '            return;',
            '        }', '    }']

    def store(o):
        ty, v = words[o]
        return f'    p_[{o // 4}] = {v};' if ty == 'u32' else f'    *({ty}*)&p_[{o // 4}] = {v};'
    order = sorted(words)
    seen = list(words)
    out = []
    # Parameters of the inline function, read in the other order.
    for h, k_, s_ in heads[:]:
        mine = [x for x in s_ if 'c_ = ' in x]
        other = [x for x in s_ if 'c_ = ' not in x]
        if len(other) > 1:
            heads.append((h, k_, mine + other[::-1]))
            heads.append((h, k_, other[::-1] + mine))
    if heads and 2 < len(holds) <= 6 and all(re.match(r'    v\d+ = ', x) for x in holds):
        h, k_, s_ = heads[0]                           # the parameters in any order
        mine = [x for x in s_ if 'c_ = ' in x]
        other = [x for x in s_ if 'c_ = ' not in x]
        for q in itertools.islice(itertools.permutations(other), 120):
            out.append('\n'.join([h] + k_ + mine + list(q) + room + rest + ['    u32* p_ = c_->cur;']
                                 + [store(o) for o in order] + [f'    c_->cur = p_ + {n};', '}']))
    if more:                                           # several commands: the buffer's pointer moves on after each
        cuts = sorted({v // 4 for v in more.values()} | {n})
        body, base = [], 0
        for c1 in cuts:
            body += [f'    p_ = c_->cur;'] if base else ['    u32* p_ = c_->cur;']
            for o in order:
                if base <= o // 4 < c1:
                    body.append(store(o).replace(f'p_[{o // 4}]', f'p_[{o // 4 - base}]'))
            body.append(f'    c_->cur = p_ + {c1 - base};')
            base = c1
        for h, k_, s_ in heads:
            out.append('\n'.join([h] + k_ + s_ + room + rest + body + ['}']))
    for body in ([store(o) for o in order], [store(o) for o in reversed(order)], [store(o) for o in seen]):
        for after in (True, False):
            step = [f'    c_->cur = p_ + {n};']
            for h, k_, s_ in heads:
                x = '\n'.join([h] + k_ + s_ + room + rest + ['    u32* p_ = c_->cur;']
                              + (body + step if after else step + body) + ['}'])
                if x not in out:
                    out.insert(0, x) if h is heads[0][0] and after and not out else out.append(x)
    return [(nd, x) for x in out]


_VZERO = '(vector float){0, 0, 0, 0}'


def vec_swaps(code):
    """[code]: the operands of one commutative vector operation swapped, or
    of all of one kind (fn_000bc0e0, vec_xor(v, mask))."""
    out, every = [], {}
    for m in re.finditer(r'\bvec_(add|xor|or|and|max|min|madd|nmsub|cmpeq)\(', code):
        j = _close(code, m.end() - 1)
        if not j:
            continue
        args = _top_split(code[m.end():j - 1])
        if len(args) != (3 if m.group(1) in ('madd', 'nmsub') else 2) or args[0].strip() == args[1].strip():
            continue
        new = [args[1].strip(), args[0].strip(), *(a.strip() for a in args[2:])]
        out.append(code[:m.start()] + f'vec_{m.group(1)}({", ".join(new)})' + code[j:])
        every[m.group(1)] = every.get(m.group(1), 0) + 1
        if len(out) >= 24:
            break
    return out


def vec_zero(code):
    """[code]: one variable holding the zero vector, for every use, for all
    but stores, or for the stores alone."""
    if code.count(_VZERO) < 2:
        return []
    lines = code.split('\n')
    top = 1
    while top < len(lines) and re.match(r'^    [\w ]+\*? \w+(?:\[\d+\])?;$', lines[top]):
        top += 1
    out = []
    for kind in ('all', 'values', 'stores'):
        body = []
        for x in lines[top:]:
            store = x.rstrip().endswith(f'= {_VZERO};')
            body.append(x.replace(_VZERO, 'z_') if kind == 'all' or (kind == 'stores') == store else x)
        if 'z_' in '\n'.join(body):
            c = '\n'.join(lines[:top] + [f'    vector float z_ = {_VZERO};'] + body)
            if c not in out:
                out.append(c)
    return out


def vec_steps(code):
    """[code]: every nested vector operation in a variable of its own,
    innermost first, as the inline functions of a vector library do; the
    first argument's steps first, or the last's."""
    out = []
    for back in (False, True):
        lines, n, done = [], int(_fresh(code)[1:-1]), False
        text = code
        for x in text.split('\n'):
            pad = re.match(r' *', x).group(0)
            if 'vec_' not in x or re.match(r'\s*(?:while|for|\}|do)\b', x) or '&&' in x or '||' in x or not x.endswith(';'):
                lines.append(x)
                continue
            guard = 0
            while guard < 60:
                guard += 1
                found = []
                for m in re.finditer(r'\bvec_(?!all_|any_|ste|st\b|extract|lde)\w+\(', x):
                    j = _close(x, m.end() - 1)
                    if j and 'vec_' not in x[m.end():j] and m.start() > len(pad) and not re.fullmatch(r'\s*c\d+_ = ', x[:m.start()]):
                        found.append((m.start(), j))
                found = [f for f in found if not re.fullmatch(r'\s*[\w>.\-]+ = ', x[:f[0]]) or f[1] != len(x) - 1]
                if not found:
                    break
                i, j = found[-1 if back else 0]
                e = x[i:j]
                if e.startswith('vec_c'):
                    pre = re.search(r'\(vector float\)$', x[:i])
                    if not pre:
                        break
                    i = pre.start()
                    e = x[i:j]
                lines.append(f'{pad}vector float c{n}_ = {e};')
                x = x.replace(e, f'c{n}_')
                n += 1
                done = True
            lines.append(x)
        c = '\n'.join(lines)
        if done and c not in out:
            out.append(c)
    return out


_SIZES = {'u8': 1, 's8': 1, 'char': 1, 'u16': 2, 's16': 2, 'short': 2, 'u32': 4, 'int': 4, 'float': 4, 'void*': 4, 'u64': 8, 'vec': 16}


def loop_members(decls, code, calls, address):
    """[(decls, code, calls)]: p + i * size + offset written as an element of
    an array member, p->v[i] (fn_00019664, a loop filling the array another
    path indexes with a parameter): all of them, or one array at a time."""
    pat = re.compile(r'FIELD\((\w+\*?), \(char\*\)(\w+|\(\w+\)) \+ \(int\)\((\w+)\) \* (\d+), (\d+)\)')
    hits = {}
    for m in pat.finditer(code):
        t, k = m.group(1), int(m.group(4))
        if t in _SIZES and k >= _SIZES[t] and (k == _SIZES[t] or k % 4 == 0):
            hits.setdefault((t, k, int(m.group(5))), None)
    if not hits:
        return []

    def write(keys):
        new = []
        for t, k, off in keys:
            pad = f'char p[{off}]; ' if off else ''
            tail = f' char q[{k - _SIZES[t]}];' if k > _SIZES[t] else ''
            ty = t.replace('*', 'p')
            new.append(f'struct lm_{address:08x}_{ty}_{k}_{off} {{ {pad}struct {{ {t} v;{tail} }} e[1]; }};' if tail else
                       f'struct lm_{address:08x}_{ty}_{k}_{off} {{ {pad}{t} e[1]; }};')

        def sub(m):
            key = (m.group(1), int(m.group(4)), int(m.group(5)))
            if key not in keys:
                return m.group(0)
            name = f'lm_{address:08x}_{key[0].replace("*", "p")}_{key[1]}_{key[2]}'
            return f'(({name}*)({m.group(2)}))->e[{m.group(3)}]' + ('.v' if key[1] > _SIZES[key[0]] else '')
        return new + list(decls), pat.sub(sub, code), calls
    keys = list(hits)
    out = [write(keys)]
    if len(keys) > 1:
        out += [write([k]) for k in keys[:8]]
    return out


def cursor_types(decls, code, calls, address):
    """[(decls, code, calls)]: a cursor kept in a structure, p = s->cur;
    p[0] = ..; p[1] = ..; s->cur = p + 2, with the types of a command
    buffer (u32*) instead of u32 fields (fn_00b45890); the words in
    ascending order, then the cursor, or as they are."""
    m = re.search(r'^( *)(v\d+) = \(u32\)\((\w+)->(f_\w+)\);$', code, re.M)
    out = []
    for m in re.finditer(r'^( *)(v\d+) = \(u32\)\((\w+)->(f_\w+)\);$', code, re.M):
        pad, v, base, f = m.groups()
        step = re.search(rf'^ *{base}->{f} = \(u32\)\((?:\(char\*\)|\(int\)\(?){v}\)? \+ (\d+)\);$', code, re.M)
        if not step or int(step.group(1)) % 4:
            continue
        ds = []
        done = False
        for d in decls:
            if re.search(rf'\b(?:unk|fm|cm)_\w*{base}\b', d) and f'u32 {f};' in d and not done:
                d, done = d.replace(f'u32 {f};', f'u32* {f};', 1), True
            ds.append(d)
        if not done:
            continue
        c = re.sub(rf'^    u32 {v};$', f'    u32* {v};', code, flags=re.M)
        c = c.replace(m.group(0), f'{pad}{v} = {base}->{f};', 1)
        words = re.compile(rf'FIELD\((\w+\*?), {v}, (\d+)\)')
        if any(int(x.group(2)) % 4 for x in words.finditer(c)):
            continue
        c = words.sub(lambda x: f'{v}[{int(x.group(2)) // 4}]' if x.group(1) == 'u32' else f'*({x.group(1)}*)&{v}[{int(x.group(2)) // 4}]', c)
        c = re.sub(rf'^( *){v}(\[\d+\]) = \(void\*\)\((.*)\);$', rf'\1{v}\2 = (u32)(\3);', c, flags=re.M)
        new = f'{base}->{f} = {v} + {int(step.group(1)) // 4};'
        plain = c.replace(step.group(0).strip(), new, 1)
        if re.search(rf'\b{base}->{f} = \(', plain):
            continue
        out.append((ds, plain, calls))
        # the writes in order, the cursor last
        lines = plain.split('\n')
        own = [i for i, x in enumerate(lines) if re.match(rf' *(?:\*\(\w+\*?\*\)&)?{v}\[\d+\] = ', x) or x.strip() == new]
        if len(own) > 1 and own[-1] - own[0] <= len(own) + 3:
            ws = sorted((x for x in (lines[i] for i in own) if x.strip() != new),
                        key=lambda x: int(re.search(rf'{v}\[(\d+)\] = ', x).group(1)))
            rest = [lines[i] for i in range(own[0], own[-1] + 1) if i not in own]
            for order in (rest + ws + [f'{pad}{new}'], ws + [f'{pad}{new}'] + rest, rest + [f'{pad}{new}'] + ws):
                out.append((ds, '\n'.join(lines[:own[0]] + order + lines[own[-1] + 1:]), calls))
    return out


_PLACE = (r'(?:FIELD\((?P<{0}t>\w+), (?P<{0}e>.*?), (?P<{0}n>\d+)\)|(?P<{0}b>\w+|\(&\w+\))(?P<{0}o>->|\.)f_(?P<{0}h>[0-9a-f]+)(?:\.v_\w+)?)')
_COPY = re.compile(r'^( *)' + _PLACE.format('l') + r' = (?:\((?:u32|int|float|void\*|u16|u8)\)\()?' + _PLACE.format('r') + r'\)?;$')


def whole_structs(decls, code, calls, address):
    """[(decls, code, calls)]: a run of member copies written as one struct
    assignment (fn_0096d058, p->v[i] = v of four floats): GCC orders the
    loads and stores of a struct copy its own way."""
    # A value read into a variable of its own first (v0 = s->x; ... d->x = v0)
    # is the same copy.
    for m in list(re.finditer(r'^ +(v\d+) = \((?:float|u32|int|void\*)\)\((.*)\);\n', code, re.M)):
        v = m.group(1)
        if len(re.findall(rf'\b{v}\b', code)) == 3 and re.fullmatch(_PLACE.format('l'), m.group(2)) \
                and re.search(rf' = (?:\(\w+\*?\)\()?{v}\)?;$', code, re.M):
            code = re.sub(rf'^( .*) = (?:\(\w+\*?\)\()?{v}\)?;$', lambda x: f'{x.group(1)} = {m.group(2)};', code.replace(m.group(0), '', 1), flags=re.M)
            code = re.sub(rf'^    [\w ]+\*? {v};\n', '', code, flags=re.M)
    lines = code.split('\n')
    types = {}
    for t in map(_members, decls):
        if t:
            for off, m in t[1].items():
                types.setdefault((t[0], off), m[0])
    tags = {m.group(2): m.group(1) for m in re.finditer(r'\b(\w+)\*? (\w+)(?=[;,)])', code)}

    def place(m, s):
        if m.group(s + 'e') is not None:
            return f'(char*)({m.group(s + "e")})', int(m.group(s + 'n')), m.group(s + 't')
        b, o, off = m.group(s + 'b'), m.group(s + 'o'), int(m.group(s + 'h'), 16)
        ty = types.get((tags.get(b, ''), off))
        return (f'(char*){b}' if o == '->' else f'(char*)&{b}'), off, ty
    rows = []
    for i, x in enumerate(lines):
        m = _COPY.match(x)
        if m:
            l, r = place(m, 'l'), place(m, 'r')
            rows.append((i, l, r, m.group(1)))
    out = []
    groups = {}
    for i, l, r, pad in rows:
        groups.setdefault((l[0], r[0], l[1] - r[1], pad), []).append((i, l[1], r[1], l[2] or r[2] or 'u32', r[2] or l[2] or 'u32'))
    for (dst, src, _, pad), rs in groups.items():
        runs, run = [], []
        for x in sorted(rs, key=lambda x: x[1]):          # members next to each other
            if run and x[1] != run[-1][1] + 4 or run and x[3] != run[-1][3]:
                runs.append(run)
                run = []
            run.append(x)
        runs.append(run)
        for run in runs:
            at = sorted(x[0] for x in run)
            t = run[0][3]
            if len(run) < 2 or t not in ('float', 'u32', 'int') or at[-1] - at[0] > 2 * len(run) + 2:
                continue
            n = len(run)
            for ty in ([t] if t == 'float' else [t, 'float']):
                name = f'ws_{ty}{n}'
                decl = f'struct ws_{address:08x}_{ty}{n} {{ {" ".join(f"{ty} m{k};" for k in range(n))} }};'
                name = f'ws_{address:08x}_{ty}{n}'
                own = re.fullmatch(r'\(char\*\)&(\w+)', src)
                byval = own and run[0][2] == 0 and tags.get(own.group(1), '').startswith('bv_') and \
                    next((x for x in decls if x.startswith(f'struct {tags[own.group(1)]} ')), '').count(';') == n + 1
                if byval:                                      # a parameter of that struct type, whole
                    name = tags[own.group(1)]
                d, s = f'{dst} + {run[0][1]}', f'{src} + {run[0][2]}'
                slots = [(d, s, [])]
                e = re.fullmatch(r'\(char\*\)\(\(char\*\)(\w+) \+ \(int\)\(\(\(?(?:u32|int)\)\((\w+)\) (<<|\*) (\d+)\)(?: \+ (\d+))?\)\) \+ (\d+)', d)
                if e and (1 << int(e.group(4)) if e.group(3) == '<<' else int(e.group(4))) % (4 * n) == 0:
                    size = 1 << int(e.group(4)) if e.group(3) == '<<' else int(e.group(4))      # an element of an array member
                    off = int(e.group(5) or 0) + int(e.group(6))
                    pre = f'char p[{off}]; ' if off else ''
                    q = f' char q[{size - 4 * n}];' if size > 4 * n else ''
                    slots.insert(0, (f'&((wa_{address:08x}*)({e.group(1)}))->e[{e.group(2)}].v', s,
                                     [f'struct wa_{address:08x} {{ {pre}struct {{ {name} v;{q} }} e[1]; }};']))
                for (d, s, more), where in itertools.product(slots, {at[0], at[-1]}):
                    if byval:
                        s = f'&{own.group(1)}'
                    for how in (0, 1):
                        new = f'{pad}*({name}*)({d}) = *({name}*)({s});' if how == 0 else \
                            f'{pad}{{ {name} w_ = *({name}*)({s}); *({name}*)({d}) = w_; }}'
                        out.append((list(decls) + more if byval else [decl] + more + list(decls), '\n'.join(new if i == where else x for i, x in enumerate(lines)
                                                                   if i == where or i not in at), calls))
    return out


def _closing(s, i):
    """Index after the parenthesis that closes s[i]."""
    n = 0
    for j in range(i, len(s)):
        n += {'(': 1, ')': -1}.get(s[j], 0)
        if n == 0:
            return j + 1
    return -1


def sum_orders(decls, code, calls, address):
    """[(decls, code, calls)]: each address sum (char*)p + (int)(i) written
    another way, one at a time and all together: GCC takes the operands of
    `add` from the source's order and types (fn_001aa480: add r9,i,p)."""
    sites = []
    for m in re.finditer(r'\(char\*\)', code):
        i = m.end()
        if code[i:i + 1] == '(':
            j = _closing(code, i)
        else:
            q = re.match(r'&?\w+(?:->f_\w+|\.f_\w+)*', code[i:])
            j = i + q.end() if q else -1
        if j < 0 or not code.startswith(' + ', j):
            continue
        k = j + 3
        if code.startswith('(int)(', k):
            e = _closing(code, k + 5)
        else:
            continue
        # a scale follows: (int)(i) * 8
        q = re.match(r' \* (\d+)', code[e:])
        e2 = e + q.end() if q else e
        sites.append((m.start(), e2, code[i:j], code[k:e2], code[k + 5:e]))
    out = []

    def forms(p, idx, raw):
        yield f'(char*)({idx} + (int)({p}))'
        yield f'({idx} + (char*)({p}))'
        yield f'(char*)((u32)({p}) + (u32)({idx}))'
        yield f'(char*)((u32)({idx}) + (u32)({p}))'
        yield f'(char*)((int)({p}) + {idx})'
        yield f'(char*)&((char*)({p}))[{idx}]'
        yield f'(char*)&((struct {{ int a; char b[4]; }}*)((char*)({p}) - 4))->b[{idx}]'
    n = 7
    for a, b, p, idx, raw in sites[:12]:
        for f in forms(p, idx, raw):
            out.append((decls, code[:a] + f + code[b:], calls))
    if len(sites) > 1:
        for w in range(n):
            c, last = code, len(code) + 1
            for a, b, p, idx, raw in reversed(sites):
                if b <= last:
                    c = c[:a] + list(forms(p, idx, raw))[w] + c[b:]
                    last = a
            out.append((decls, c, calls))
    return out


def operand_orders(decls, code, calls, address):
    """[(decls, code, calls)]: the operands of one commutative operation of
    two whole terms exchanged, also of == and != (fn_003ca288, fn_00b977d8)."""
    out = []
    for m in re.finditer(r' (\+|\^|&|\||\*|==|!=) ', code):
        i, j = m.start(), m.end()
        # the term before: (cast)(...), name, name->f_x
        a = i
        if code[a - 1] == ')':
            n = 0
            while a > 0:
                a -= 1
                n += {')': 1, '(': -1}.get(code[a], 0)
                if n == 0:
                    break
            while True:
                q = re.search(r'(?:\((?:\w+ ?)+\**\)|\b(?:FIELD|\w*fn_\w+))$', code[:a])
                if not q:
                    break
                a = q.start()
        else:
            q = re.search(r'(?:\((?:\w+ ?)+\**\))*&?\w+(?:(?:->|\.)\w+)*$', code[:i])
            if not q:
                continue
            a = q.start()
        q = re.match(r'(?:!|~)?(?:\((?:\w+ ?)+\**\))*', code[j:])
        b = j + q.end()
        q = re.match(r'(?:FIELD|\w*fn_\w+)?\(', code[b:])
        if q:
            b = _closing(code, b + q.end() - 1)
            if b < 0:
                continue
        else:
            q = re.match(r'-?&?\w+(?:(?:->|\.)\w+)*', code[b:])
            if not q:
                continue
            b += q.end()
        l, r = code[a:i], code[j:b]
        if l.count('(') != l.count(')') or r.count('(') != r.count(')') or re.fullmatch(r'-?\d+', r) and m.group(1) in '+*':
            continue
        out.append((decls, code[:a] + r + m.group(0) + l + code[b:], calls))
    return out[:30]


def compounds(decls, code, calls, address):
    """[(decls, code, calls)]: x = (T)((int)(x) + (int)(y)) as x += y
    (fn_0004f858: add r0,r0,r31, the member first), one at a time and all."""
    lines = code.split('\n')
    hits = {}
    for i, x in enumerate(lines):
        m = re.match(r'^( +)(\S.*?) = \((\w+\*?)\)\((.*)\);$', x)
        if not m or m.group(3).endswith('*'):
            continue
        pad, dst, _, e = m.groups()
        q = re.match(rf'(?:\((?:int|u32|char\*|float)\))*\(?{re.escape(dst)}\)? (\+|-|\||&|\^|\*|<<|>>) (.*)$', e)
        if q and q.group(2).count('(') == q.group(2).count(')'):
            hits[i] = f'{pad}{dst} {q.group(1)}= {q.group(2)};'
            continue
        q = re.match(rf'(.*) (\+|\||&|\^|\*) (?:\((?:int|u32|char\*|float)\))*\(?{re.escape(dst)}\)?$', e)
        if q and q.group(1).count('(') == q.group(1).count(')'):
            hits[i] = f'{pad}{dst} {q.group(2)}= {q.group(1)};'
    out = [(decls, '\n'.join(hits[k] if k == i else x for k, x in enumerate(lines)), calls) for i in hits]
    if len(hits) > 1:
        out.insert(0, (decls, '\n'.join(hits.get(k, x) for k, x in enumerate(lines)), calls))
    return out[:20]


def signed_wides(decls, code, calls, address):
    """[(decls, code, calls)]: 64-bit members as long long instead of u64
    (fn_00ab1598: bgtlr, a signed compare)."""
    out = []
    if any(re.search(r'\bu64 f_', d) for d in decls):
        ds = [re.sub(r'\bu64 (?=f_)', 'long long ', d) for d in decls]
        out += [(ds, code, calls), (ds, re.sub(r'\bu64\b', 'long long', code), calls)]
    if re.search(r'\bu64\b', code):
        out.append((decls, re.sub(r'\bu64\b', 'long long', code), calls))
    return out


def any_moves(decls, code, calls, address):
    """[(decls, code, calls)]: one statement of a run of plain statements
    moved to every other place in the run, whatever it depends on: only an
    exact match counts, and that proves the order was right."""
    lines = code.split('\n')
    out = []
    i = 1
    while i < len(lines):
        j = i
        pad = re.match(r' *', lines[i]).group(0)
        while j < len(lines) and re.match(rf'{pad}(?! )(?!return|goto|break|continue|if|for|while|do|switch|case)[^{{}}]* = [^{{}}]*;$', lines[j]):
            j += 1
        if j - i > 1:
            for a in range(i, j):
                rest = lines[i:a] + lines[a + 1:j]
                for b in range(j - i):
                    if b not in (a - i, a - i - 1):
                        out.append((decls, '\n'.join(lines[:i] + rest[:b] + [lines[a]] + rest[b:] + lines[j:]), calls))
        i = max(j, i + 1)
    return out if len(out) <= 1500 else []


def byte_casts(decls, code, calls, address):
    """[(decls, code, calls)]: (u32)(E) & 0xff as (u8)(E), & 0xffff as (u16)(E)
    (fn_008274b4: `(u8)(p->t - 80) <= 3` keeps its clrlwi), all and one at a
    time; also signed."""
    sites = []
    for m in re.finditer(r'\((?:u32|int|unsigned long long)\)\(', code):
        e = _closing(code, m.end() - 1)
        q = re.match(r' & 0x(ff|ffff)\b(?!f)', code[e:]) if e > 0 else None
        if q:
            sites.append((m.start(), e + q.end(), code[m.end() - 1:e], 8 if q.group(1) == 'ff' else 16))
    # not nested in each other
    sites = [s for i, s in enumerate(sites) if not any(t[0] < s[0] and s[1] <= t[1] for t in sites)]
    if not sites:
        return []

    def write(pick, sign):
        c = code
        for a, b, e, n in reversed(sites):
            if (a, b, e, n) in pick:
                c = c[:a] + f'({sign}{n}){e}' + c[b:]
        return c
    out = [(decls, write(sites, 'u'), calls), (decls, write(sites, 's'), calls)]
    if len(sites) > 1:
        out += [(decls, write([s], t), calls) for s in sites[:8] for t in 'us']
    return out


def wide_results(decls, code, calls, address):
    """[(decls, code, calls)]: 64-bit results: a callee's result, the variable
    holding it and the function's own result long long (fn_00b9a970: subf of
    two doublewords returned without extsw)."""
    head, body = code.split('\n', 1)
    out = []
    ret = re.match(r'(int|u32|void\*) (?=fn_)', head)
    heads = [head] + ([re.sub(r'^\S+ ', 'long long ', head)] if ret else [])
    for t in dict.fromkeys(re.findall(r'^    (?:int|u32|void\*) (t\d+);$', body, re.M)):
        m = re.search(rf'^ *{t} = (?:\(\w+\*?\)\()?((?:fn|stub)_\w+)\(', body, re.M)
        if not m:
            continue
        name = m.group(1)
        ks = {}
        hit = False
        for k, v in calls.items():
            if name in str(k) or name in str(v):
                hit = True
            ks[k] = v
        ds = [re.sub(rf'\b(?:int|u32|void\*) (?={name}\()', 'long long ', d) for d in decls]
        b = re.sub(rf'^    (?:int|u32|void\*) {t};$', f'    long long {t};', body, flags=re.M)
        b2 = '\n'.join(re.sub(r'\((?:int|u32)\)(?=\()', '', x) if re.search(rf'\b{t}\b(?! = )', x) else x for x in b.split('\n'))
        for h in heads:
            for x in (b, b2):
                y = x
                if h != head:
                    y = re.sub(r'\breturn (?:\((?:int|u32|void\*)\))?\(', 'return (long long)(', x)
                out.append((ds, h + '\n' + y, _wide_callee(calls, name)))
    return out


def _wide_callee(calls, name):
    """The calls with the callee's declared result long long."""
    a = int(re.search(r'[0-9a-f]{8}', name).group(0), 16)
    return {k: ('long long', *v[1:]) if (k == a or isinstance(k, tuple) and a in k) and isinstance(v, tuple) else v
            for k, v in calls.items()}


def narrow_copies(decls, code, calls, address):
    """[(decls, code, calls)]: an int parameter or result the code narrows
    somewhere ((u8)a1, & 0xff) narrowed once, in a variable every use reads
    (fn_002ecd30: the index masked too)."""
    out = []
    head, body = code.split('\n', 1)
    for t, a in re.findall(r'\b(int|u32) (a\d+)(?=[,)])', head):
        for n in ('u8', 'u16', 'signed char', 'short'):
            short = {'u8': r'0xff\b', 'u16': r'0xffff\b'}.get(n)
            if not (re.search(rf'\({n}\)\(?{a}\b', body) or short and re.search(rf'\({a}\) & {short}', body)):
                continue
            h = re.sub(rf'\b{t} {a}(?=[,)])', f'{t} {a}_', head)
            b = re.sub(rf'\({n}\){a}\b', a, body)
            if short:
                b = re.sub(rf'\((?:\(\w+\))?\({a}\) & {short}\)', a, b)
            out += [(decls, f'{h}\n    {n} {a} = ({n}){a}_;\n{b}', calls)]
    for t in dict.fromkeys(re.findall(r'^    (?:int|u32) ((?:t|v)\d+);$', body, re.M)):
        for n, mask in (('u8', '0xff'), ('u16', '0xffff'), ('bool', '0xff')):
            if not re.search(rf'\({t}\) & {mask}\b', body) and not re.search(rf'\({n}\)\(?{t}\b', body):
                continue
            b = re.sub(rf'^    (?:int|u32) {t};$', f'    {n} {t};', body, flags=re.M)
            b = re.sub(rf'\((?:\((?:int|u32)\))?\({t}\) & {mask}\)', t, b)
            b = re.sub(rf'\((?:int|u32)\)\({t}\) & {mask}\b', t, b)
            out.append((decls, head + '\n' + b, calls))
    return out


def pointer_nulls(decls, code, calls, address):
    """[(decls, code, calls)]: an address compared with 0 as a pointer in a
    variable of its own (fn_0028bea4: addi 16 before the compare)."""
    out = []
    for m in re.finditer(r'^( +)if \(\(int\)\(', code, re.M):
        e = _closing(code, m.end() - 1)
        q = re.match(r' (==|!=) \(int\)\(0\)\) \{', code[e:]) if e > 0 else None
        x = code[m.end() - 1:e]
        if not q or ' + ' not in x:
            continue
        inner = x[1:-1]
        ptr = re.sub(r'^\(int\)\((\w+(?:->f_\w+)?)\) \+ \(int\)', r'(char*)(\1) + (int)', inner)
        for how in (inner, ptr):
            new = f'{m.group(1)}char* pn_ = (char*)({how});\n{m.group(1)}if (pn_ {q.group(1)} 0) {{'
            rest = code[e + q.end():]
            out.append((decls, code[:m.start()] + new + rest, calls))
            out.append((decls, code[:m.start()] + new + rest.replace(inner, 'pn_'), calls))
            bare = re.sub(r'\((?:int|u32|char\*)\)', '', inner)
            v = re.sub(r'\(void\*\)\(' + re.escape(inner) + r'\)', '(void*)(pn_)', rest)
            if v != rest:
                out.append((decls, code[:m.start()] + new + v, calls))
    return out[:16]


def fall_offs(decls, code, calls, address):
    """[(decls, code, calls)]: a return removed so that its path runs off the
    end of a function with a result (fn_00291148: r3 as the callee left it),
    one at a time and all that return no computed value."""
    lines = code.split('\n')
    if lines[0].startswith('void '):
        return []
    at = [i for i, x in enumerate(lines) if re.match(r' +return\b.*;$', x)]
    out = []
    for i in at:
        x = lines[i]
        out.append((decls, '\n'.join(lines[:i] + lines[i + 1:]), calls))
        pad = re.match(r' *', x).group(0)
        if len(at) > 1:
            out.append((decls, '\n'.join(lines[:i] + [f'{pad}return ({lines[0].split(" ")[0]})(0);'] + lines[i + 1:]), calls))
    simple = [i for i in at if re.fullmatch(r' +return (?:\(\w+\*?\))*\(?\w+\)*;', lines[i])]
    if 1 < len(simple) < len(at):
        out.append((decls, '\n'.join(x for i, x in enumerate(lines) if i not in simple), calls))
    return out[:12]


def joint_results(decls, code, calls, address):
    """[(decls, code, calls)]: the function's result type and that of the
    callees whose result it returns changed together (fn_00453c04, 29 copies:
    `return f(...)` of a pointer is a tail call, of an int needs extsw)."""
    head, body = code.split('\n', 1)
    m = re.match(r'(\w+\*?|unsigned char|long long) (?=fn_)', head)
    if not m or m.group(1) == 'void':
        return []
    names = {}
    for t in dict.fromkeys(re.findall(r'^    \S+(?: \S+)? (t\d+);$', body, re.M)):
        q = re.search(rf'^ *{t} = (?:\(\w+\*?\)\()?((?:fn|stub)_\w+)\(', body, re.M)
        if q and re.search(rf'\breturn [^;]*\b{t}\b', body):
            names[t] = q.group(1)
    out = []
    for ty in ('void*', 'int', 'u32', 'bool', 'u8', 'long long'):
        if ty == m.group(1) and not names:
            continue
        h = head.replace(m.group(0), ty + ' ', 1)
        b = re.sub(rf'\breturn \({re.escape(m.group(1))}\)\(', f'return ({ty})(', body)
        if ty != m.group(1):
            out.append((decls, h + '\n' + b, calls))
        if not names:
            continue
        k = calls
        for t, name in names.items():
            a = int(re.search(r'[0-9a-f]{8}', name).group(0), 16)
            k = {x: (ty, *v[1:]) if (x == a or isinstance(x, tuple) and a in x) and isinstance(v, tuple) else v for x, v in k.items()}
            b = re.sub(rf'^    \S+(?: \S+)? {t};$', f'    {ty} {t};', b, flags=re.M)
        out.append((decls, h + '\n' + b, k))
    return out


def clamped_calls(decls, code, calls, address):
    """[(decls, code, calls)]: two branches alike but for one expression, as
    GCC duplicates or shares the code after `if (s > 65535) s = 65535;`
    (fn_0041413c, 20 copies): written with that variable once."""
    lines = code.split('\n')
    out = []
    for i, x in enumerate(lines):
        m = re.match(r'^( *)if \((.*)\) \{$', x)
        if not m:
            continue
        pad, cond = m.groups()
        j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith(pad + '}')), None)
        if j is None:
            continue
        one = lines[i + 1:j]
        if lines[j] == pad + '} else {':
            e = next((k for k in range(j + 1, len(lines)) if lines[k] == pad + '}'), None)
            if e is None:
                continue
            two, rest = lines[j + 1:e], lines[e + 1:]
        elif lines[j] == pad + '}':
            two, rest = lines[j + 1:j + 1 + len(one)], lines[j + 1 + len(one):]
            if not one or not one[-1].strip().startswith('return'):
                continue
        else:
            continue
        if len(one) != len(two) or not one or len(one) > 8:
            continue
        # the results' names: the second branch's t2 is the first's t1
        for x1, x2 in zip(one, two):
            m1, m2 = re.match(r' *(t\d+) = ', x1), re.match(r' *(t\d+) = ', x2)
            if m1 and m2 and m1.group(1) != m2.group(1):
                two = [re.sub(rf'\b{m2.group(1)}\b', m1.group(1), y) for y in two]
        diff = [k for k in range(len(one)) if one[k].strip() != two[k].strip()]
        if len(diff) != 1:
            continue
        a, b = one[diff[0]].strip(), two[diff[0]].strip()
        p = 0
        while p < min(len(a), len(b)) and a[p] == b[p]:
            p += 1
        ea = eb = None
        while p > 0:                                       # the innermost parenthesis that holds the difference
            if a[p - 1] == '(':
                x, y = _closing(a, p - 1), _closing(b, p - 1)
                if x > 0 and y > 0 and a[x:] == b[y:]:
                    ea, eb = a[p:x - 1], b[p:y - 1]
                    break
            p -= 1
        if not ea or not eb:
            continue
        ta = one[diff[0]]
        use = [y if k != diff[0] else ta.replace(f'({ea})', '(cl_)', 1) for k, y in enumerate(one)]
        for t in ('int', 'u32', 'float') if not re.search(r'\d\.\d', ea + eb) else ('float',):
            c1, c2 = cond.replace(ea, 'cl_'), cond.replace(eb, 'cl_')
            for first, c, other in ((ea, f'!({c1})', eb), (eb, c2, ea)):
                new = [f'{pad}{t} cl_ = {first};', f'{pad}if ({c}) {{', f'{pad}    cl_ = {other};', pad + '}'] + [y[4:] if y.startswith(pad + '    ') else y for y in use]
                out.append((decls, '\n'.join(lines[:i] + new + rest), calls))
    return out[:18]


def _pads(address):
    """[(callee address, words after a `li r4,n` or None, is a stub)] for the
    calls in the function's landing pads, in order, without _Unwind_Resume;
    None without pads."""
    from common import Original, load_functions
    from lift import NOP, TOC_RESTORE, UNWIND_RESUME, branch_target, s16
    global _PAD_SRC
    if _PAD_SRC is None:
        _PAD_SRC = (Original(), load_functions())
    orig, functions = _PAD_SRC
    size = functions[address]
    w = struct.unpack(f'>{size // 4}I', orig.read(address, size))
    bl = {i: branch_target(address + 4 * i, x) for i, x in enumerate(w) if x >> 26 == 18 and x & 3 == 1}
    ends = [i for i, t in bl.items() if t in UNWIND_RESUME]
    if not ends:
        return None
    start = max([i for i in range(ends[0]) if w[i] == 0x4E800020 or w[i] >> 26 == 18 and w[i] & 3 == 0], default=0)
    out = []
    li = None
    for i in range(start + 1, len(w) - 1):
        if w[i] >> 16 == 0x3880:
            li = s16(w[i] & 0xFFFF)
        if i in bl:
            if bl[i] not in UNWIND_RESUME:
                out.append((bl[i], li, w[i + 1] not in (NOP, TOC_RESTORE)))
            li = None
    return out


_PAD_SRC = None


def _statements(lines, i, j):
    """[(first, after last)] of the statements in lines i..j at one depth."""
    out = []
    while i < j:
        k = i + 1
        if lines[i].rstrip().endswith('{'):
            pad = re.match(r' *', lines[i]).group(0)
            while k < j and not (lines[k].startswith(pad + '}') and not lines[k].rstrip().endswith('{')):
                k += 1
            k += 1
        out.append((i, k))
        i = k
    return out


def _types(head, lines):
    types = {}
    inside = head[head.index('(') + 1:head.rindex(')')]
    for p in inside.split(','):
        m = re.match(r'\s*(.+?[ *&])(\w+)$', p)
        if m:
            types[m.group(2)] = m.group(1).strip()
    for x in lines:
        m = re.match(r'^    ((?:unsigned |signed |long |vector )*\w+\*?) (\w+)(\[\d+\])?(?: __attribute__.*)?;$', x)
        if m:
            types[m.group(2)] = m.group(1) + (m.group(3) or '')
    return types


def _no_early_returns(code):
    """A void function's `if (C) { return; } S; return;` as `if (!C) { S; }`."""
    if not code.startswith('void ') and '\nvoid fn_' not in code:
        return code
    for _ in range(4):
        m = re.search(r'^( *)if \((.*)\) \{\n +return;\n\1\}\n((?:\1[^\n]*\n)+?)(?:\1return;\n)?(?=(?:    )*\})', code, re.M)
        if not m or len(m.group(1)) % 4 or not code[m.end():].startswith(m.group(1)[4:] + '}'):
            break
        ind, cond, body = m.groups()
        c = re.fullmatch(r'\(int\)\((.*)\) (==|!=) \(int\)\(0\)', cond)
        cond = f'(int)({c.group(1)}) {"!=" if c.group(2) == "==" else "=="} (int)(0)' if c else f'!({cond})'
        inner = ''.join('    ' + x + '\n' for x in body.rstrip('\n').split('\n'))
        code = code[:m.start()] + f'{ind}if ({cond}) {{\n{inner}{ind}}}\n' + code[m.end():]
    return re.sub(r'\n    return;\n\}', '\n}', code)


def cleanup_objects(decls, code, calls, address):
    """[(decls, code, calls)]: the calls a landing pad repeats made by the
    destructor of a local object (fn_009ad850, fn_00046184; the smart
    pointers of fn_00aecf9c), created at one of the places before them."""
    pads = _pads(address)
    if pads is None or 'struct cu_' in ''.join(decls):
        return []
    code = _no_early_returns(code)
    names = {f'{a:08x}' for a, _, _ in pads}
    lines = code.split('\n')
    if '{' not in lines[0]:
        return []
    types = _types(lines[0], lines[1:])
    first = 1
    while first < len(lines) and re.match(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?(?: __attribute__.*)?;$', lines[first]):
        first += 1
    end = len(lines) - 1
    while end > 0 and lines[end] != '}':
        end -= 1
    st = _statements(lines, first, end)
    tail = st.pop() if st and re.match(r'    return\b', lines[st[-1][0]]) else None
    out = []
    ret = ''.join(lines[tail[0]:tail[1]]) if tail else ''
    # a release through a virtual call only (fn_009c1d7c): the last statements
    hit = [n for n, (a, b) in enumerate(st) if '->vf' in ' '.join(lines[a:b]) or n == len(st) - 1][-3:] if not pads else [n for n, (a, b) in enumerate(st) if any(x in ' '.join(lines[a:b]) for x in names)]
    for n in sorted(set(hit), reverse=True)[:3]:
        block = lines[st[n][0]:st[-1][1]]
        text = '\n'.join(block)
        void = False
        own = [t for t in dict.fromkeys(re.findall(r'\b([tv]\d+) = ', text))]
        if any(re.search(rf'\b{t}\b', ret) for t in own):
            void = True
        # `else` arms that only set a value nobody needs
        text = re.sub(r'\n( *)\} else \{\n *v\d+ = [^\n]*\n *\}', r'\n\1}', text)
        text = re.sub(r'^ *v\d+ = \(\w+\*?\)\([tv]\d+\);\n?', '', text, flags=re.M)
        text = re.sub(r'\bt\d+ = (?=(?:fn|stub)_)', '', text)
        if re.search(r'\breturn\b|\bgoto\b', text):
            continue
        local = [x for x in own if re.search(rf'\b{x}\b', text)]
        free = [x for x in dict.fromkeys(re.findall(r'\b(?:[avt]\d+|l\d*)\b', re.sub(r'(?:->|\.)\w+', '', text)))
                if x in types and x not in local]
        if any(re.search(r'\[', types[x]) for x in free + local):
            continue
        name = f'cu_{address:08x}_{len(st)}'
        def member(x):
            return f'{types[x]}& {x};' if re.fullmatch(r'l\d*', x) else f'{types[x]} {x};'
        params = ', '.join(f'{types[x]}{"&" if re.fullmatch(chr(108) + "[0-9]*", x) else ""} {x}_' for x in free)
        inits = ', '.join(f'{x}({x}_)' for x in free)
        body = ' '.join(x.strip() for x in text.split('\n'))
        decl = (f'struct {name} {{ {" ".join(member(x) for x in free)} {name}({params}){" : " + inits if inits else ""} {{}} '
                f'~{name}() {{ {" ".join(f"{types[x]} {x};" for x in local)} {body} }} }};')
        if void or not tail:
            heads = [(re.sub(r'^\S+(?: long)? (?=fn_)', 'void ', lines[0]), [])]
        else:
            heads = [(lines[0], lines[tail[0]:tail[1]])]
            if not ret.strip().startswith('return;'):
                heads.append((re.sub(r'^\S+(?: long)? (?=fn_)', 'void ', lines[0]), []))
        ready = first                                         # every captured value is set
        for a, b in st[:n]:
            if any(re.search(rf'\b{x} = ', y) for x in free for y in lines[a:b]):
                ready = b
        spots = [ready] + [b for a, b in st[:n] if b > ready][:4]
        for h, r in heads:
            for s in spots:
                new = [h] + lines[1:s] + [f'    {name} g_({", ".join(free)});' if free else f'    {name} g_;'] + lines[s:st[n][0]] + r + lines[end:]
                out.append((list(decls) + [decl], '\n'.join(new), calls))
    return out


def new_objects(decls, code, calls, address):
    """[(decls, code, calls)]: t = alloc(n); ctor(t, ...) as `new T(...)` of a
    class with its own operator new and delete: the landing pad frees the
    memory if the constructor throws (fn_00aefa34)."""
    pads = _pads(address)
    if not pads:
        return []
    out = []
    lines = code.split('\n')
    for a, li, stub in pads:
        if f'{a:08x}' in code or f'_{a:08x}(' in ''.join(decls):
            continue
        dname = f'{"stub" if stub else "fn"}_{a:08x}'
        k = dict(calls)
        k[a] = ('void', ['void*'] + (['int'] if li is not None else []), stub)
        for i, x in enumerate(lines):
            m = re.match(r'^( +)([tv]\d+) = (?:\(void\*\)\()?((?:fn|stub)_\w+)\((.*)\);$', x)
            if not m:
                continue
            pad, t, alloc, arg = m.groups()
            q = re.search(r'\((\d+)\)', arg)
            size = li if li is not None else int(q.group(1)) if q else None
            if not size or size < 1 or size > 1 << 20:
                continue
            for j in range(i + 1, min(i + 6, len(lines))):
                c = re.match(rf'^ +(?:([tv]\d+) = )?((?:fn|stub)_\w+)\(\((?:void\*|int|u32)\)\({t}\)(?:, (.*))?\);$', lines[j])
                if not c:
                    continue
                ctor, rest = c.group(2), c.group(3) or ''
                types, p, args = [], 0, []
                for z in _split_args(rest):
                    y = re.match(r'\((u?\w+\*?)\)\(', z)
                    types.append(y.group(1) if y else 'int')
                    args.append(z)
                name = f'nw_{address:08x}_{i}'
                ps = ', '.join(f'{ty} p{n}' for n, ty in enumerate(types))
                inner = ''.join(f', p{n}' for n in range(len(types)))
                cast = re.search(r'\(\((void\*|int|u32)\)\(' + t, lines[j]).group(1)
                delete = (f'static void operator delete(void* p, __SIZE_TYPE__ n) {{ {dname}(p, (int)n); }}' if li is not None else
                          f'static void operator delete(void* p) {{ {dname}(p); }}')
                asize = arg.replace(f'({size})', '(n)', 1) if q and int(q.group(1)) == size else arg
                decl = (f'struct {name} {{ char p[{size}]; {name}({ps}) {{ {ctor}(({cast})(this){inner}); }} '
                        f'static void* operator new(__SIZE_TYPE__ n) {{ return (void*){alloc}({asize}); }} {delete} }};')
                ty = next((re.match(r' *(\S+)', y).group(1) for y in lines if re.match(rf'^    \w+\*? {t};$', y)), 'void*')
                mid = lines[i + 1:j]
                tail = lines[j + 1:]
                if c.group(1) and re.search(rf'\b{c.group(1)}\b', '\n'.join(tail)):
                    tail = [re.sub(rf'\b{c.group(1)}\b', t, y) for y in tail]
                new = lines[:i] + mid + [f'{pad}{t} = ({ty})(new {name}({", ".join(args)}));'] + tail
                out.append((list(decls) + [decl], '\n'.join(new), k))
                break
    return out


def _split_args(s):
    out, n, cur = [], 0, ''
    for ch in s:
        n += {'(': 1, ')': -1}.get(ch, 0)
        if ch == ',' and n == 0:
            out.append(cur.strip())
            cur = ''
        else:
            cur += ch
    return out + ([cur.strip()] if cur.strip() else [])


def _pad_calls(address, stores=False):
    """[(callee, stub, [argument, ...])] of a function with one landing pad
    (one _Unwind_Resume) that only makes calls: an argument is ('a', n, offset)
    for a parameter kept in a register, ('r', register, offset) for another
    value, or ('i', number). None if the pad does anything else; with stores
    also (None, parameter, offset) for a global's address stored in an object."""
    from lift import NOP, TOC_RESTORE, UNWIND_RESUME, branch_target, s16
    _pads(address)
    orig, functions = _PAD_SRC
    size = functions[address]
    w = struct.unpack(f'>{size // 4}I', orig.read(address, size))
    ends = [i for i, x in enumerate(w) if x >> 26 == 18 and x & 3 == 1 and branch_target(address + 4 * i, x) in UNWIND_RESUME]
    if len(ends) != 1:
        return None
    start = max([i for i in range(ends[0]) if w[i] == 0x4E800020 or w[i] >> 26 == 18 and w[i] & 3 == 0], default=0)
    keep = {}
    for i in range(start):                                 # mr rN,r3.. / clrldi rN,r3,32 before the first call
        x = w[i]
        if x >> 26 == 18 and x & 1:
            break
        rs, ra, rb = x >> 21 & 31, x >> 16 & 31, x >> 11 & 31
        if ra >= 14 and 3 <= rs <= 10 and (x >> 26 == 31 and (x >> 1 & 1023) == 444 and rs == rb
                                           or x >> 26 == 30 and x & 0xFFFF == 0x0020):
            keep.setdefault(ra, ('a', rs - 3, 0))
    regs = {r: keep.get(r, ('r', r, 0)) for r in range(14, 32)}
    out = []
    for i in range(start + 1, ends[0]):
        x = w[i]
        op, rs, ra, rb = x >> 26, x >> 21 & 31, x >> 16 & 31, x >> 11 & 31
        if x in (NOP, TOC_RESTORE):
            continue
        if op == 18 and x & 3 == 1:
            args = []
            for r in range(3, 11):
                if r not in regs:
                    break
                args.append(regs[r])
            out.append((branch_target(address + 4 * i, x), w[i + 1] not in (NOP, TOC_RESTORE), args))
            regs = {r: v for r, v in regs.items() if r >= 14}
        elif op == 31 and (x >> 1 & 1023) == 444 and rs == rb:
            regs[ra] = regs.get(rs, ('x', 0, 0))
        elif op == 30 and x & 0xFFFF == 0x0020:            # clrldi ra,rs,32
            regs[ra] = regs.get(rs, ('x', 0, 0))
        elif op == 14 and ra == 0:
            regs[rs] = ('i', s16(x & 0xFFFF), 0)
        elif op == 14 and regs.get(ra, 'x')[0] in 'ar':
            k = regs[ra]
            regs[rs] = (k[0], k[1], k[2] + s16(x & 0xFFFF))
        elif op == 32 and ra == 2:
            regs[rs] = ('g', x & 0xFFFF, 0)
        elif stores and op == 36 and regs.get(ra, 'x')[0] == 'a' and regs.get(rs, 'x')[0] in 'gr':
            out.append((None, regs[ra][1], regs[ra][2] + s16(x & 0xFFFF)))
        else:
            return None
    if stores:
        return None if any(k[0] in 'xg' for c, _, args in out if c for k in args) else out
    if not out or any(k[0] in 'xg' for _, _, args in out for k in args):
        return None
    return out


def pad_guards(decls, code, calls, address):
    """[(decls, code, calls)]: a cleanup that only runs when something throws
    (a base class's destructor in a constructor, fn_00939130; the memory of a
    `new`): a local object with that destructor, armed after one of the
    statements and disarmed at the end (or before a later statement)."""
    if ' g_;' in code or ' g_(' in code:
        return []
    pads = _pads(address) and _pad_calls(address)
    if not pads:
        return []
    lines = code.split('\n')
    types = _types(lines[0], lines[1:])
    params = [m.group(1) for m in (re.search(r'(\w+)$', p.strip()) for p in lines[0][lines[0].index('(') + 1:lines[0].rindex(')')].split(',')) if m and m.group(1) != 'void']
    first = 1
    while first < len(lines) and re.match(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?(?: __attribute__.*)?;$', lines[first]):
        first += 1
    end = len(lines) - 1
    while end > 0 and lines[end] != '}':
        end -= 1
    st = _statements(lines, first, end)
    if len(st) < 1:
        return []
    unknown = sorted({k[1] for _, _, args in pads for k in args if k[0] == 'r'})
    if len(unknown) > 1:
        return []
    values = [v for v in types if re.fullmatch(r'[tv]\d+', v)] + params if unknown else [None]
    k = dict(calls)
    out = []
    for value in values[:6]:
        used = {}
        body = []
        bad = False
        for callee, stub, args in pads:
            text, ts = [], []
            for a in args:
                if a[0] == 'i':
                    text.append(str(a[1]))
                    ts.append('int')
                    continue
                name = value if a[0] == 'r' else params[a[1]] if a[1] < len(params) else None
                if name is None or name not in types or '[' in types[name] or types[name] in ('float', 'double'):
                    bad = True
                    break
                used.setdefault(name, f'p{len(used)}')
                text.append(f'(void*)((char*)p.{used[name]} + {a[2]})' if a[2] else f'(void*)p.{used[name]}')
                ts.append('void*')
            if bad:
                break
            name = f'{"stub" if stub else "fn"}_{callee:08x}'
            if callee in k:                                # the types the code gives it already
                ts = k[callee][1]
                if len(ts) > len(text) or any(t.startswith(('bv_', 'float', 'double')) for t in ts):
                    bad = True
                    break
                text = text[:len(ts)]
            else:
                k[callee] = ('void', ts, stub)
            body.append(f'{name}({", ".join(f"({t})({x})" for t, x in zip(ts, text))});')
        if bad:
            continue
        lead = next(iter(used), None)
        if lead is None:
            continue
        for whole in ('void*', 'int'):
            name = f'cu_{address:08x}_{"v" if whole == "void*" else "i"}{len(used)}{value or ""}'
            fields = ' '.join(f'{whole} {f};' for f in used.values())
            inner = ' '.join(re.sub(r'\bp\.(p\d)', r'\1', x) for x in body)
            decl = f'struct {name} {{ {fields} int on; ~{name}() {{ if (on) {{ {inner} }} }} }};'
            arm = [f'    g_.{f} = ({whole})({v});' for v, f in used.items()][::-1] + ['    g_.on = 1;']
            spots = [first] + [b for a, b in st]
            if value and re.match(r'[tv]', value):
                spots = [b for a, b in st if any(re.search(rf'\b{value} = ', y) for y in lines[a:b])]
            returns = [n for n in range(first, end) if re.match(r' *return\b', lines[n])]
            for s in spots[:-1] if len(spots) > 1 else spots:
                offs = [end if not (st and re.match(r' *return\b', lines[st[-1][0]])) else st[-1][0]]
                offs += [a for a, b in st if a > s and a < offs[0]][::-1][:2]
                for o in offs:
                    if o <= s:
                        continue
                    base = lines[1:first]
                    # member addresses taken before the first call, as an
                    # inlined destructor's `this` is (fn_00939130)
                    early = list(dict.fromkeys(m for y in lines[first:end] for m in re.findall(r'\(void\*\)\((\(&a\d+->f_[0-9a-f]+\))\)', y)))
                    for hoist in ([], early[::-1], early) if len(early) > 1 else ([], early) if early else ([],):
                        inner = [f'    {name} g_;'] + ([] if s == first else ['    g_.on = 0;'])
                        inner = ['    {'] + inner
                        rest = []
                        for n in range(first, end):
                            if n == s:
                                inner += [f'    ad{early.index(y)} = (void*){y};' for y in hoist] + arm
                            to = rest if n >= o else inner
                            if n == o:
                                inner += ['    g_.on = 0;', '    }']
                            if n in returns and s < n < o:
                                to.append(re.match(r' *', lines[n]).group(0) + 'g_.on = 0;')
                            y = lines[n]
                            if n >= s:
                                for z in hoist:
                                    y = y.replace(f'(void*)({z})', f'(void*)(ad{early.index(z)})')
                            to.append(y)
                        if o >= end:
                            inner += ['    g_.on = 0;', '    }']
                        new = [lines[0]] + base + [f'    void* ad{early.index(y)};' for y in sorted(hoist)] + inner + rest + lines[end:]
                        out.append((list(decls) + [decl], '\n'.join(new), dict(k)))
    return out[:120]


def _pad_text(address, calls, every=False):
    """(destructor text, calls) of a function's landing pads as code on `this`
    (the first parameter): loads, stores, calls and `if (x)` around them;
    `@` stands for a global's address. The pads of several regions fall into
    each other, so only the longest is read. None for anything else."""
    from lift import NOP, TOC_RESTORE, UNWIND_RESUME, branch_target, s16
    if _pads(address) is None:
        return None
    orig, functions = _PAD_SRC
    size = functions[address]
    w = struct.unpack(f'>{size // 4}I', orig.read(address, size))
    ends = [i for i, x in enumerate(w) if x >> 26 == 18 and x & 3 == 1 and branch_target(address + 4 * i, x) in UNWIND_RESUME]
    if len(ends) != 1 and not every or not ends:
        return None
    start = max([i for i in range(ends[0]) if w[i] == 0x4E800020 or w[i] >> 26 == 18 and w[i] & 3 == 0], default=0)
    # what the saved registers hold: ('a', offset) = this + offset, ('g',) = a global's address
    val = {3: ('a', 0)}
    keep = {}
    for i in range(start):
        x = w[i]
        op, rs, ra, rb = x >> 26, x >> 21 & 31, x >> 16 & 31, x >> 11 & 31
        if op == 18 and x & 1 or op == 19:
            val = {r: v for r, v in val.items() if r >= 14}
            continue
        d, v = None, None
        if op == 31 and (x >> 1 & 1023) == 444 and rs == rb or op == 30 and x & 0xFFFF == 0x0020:
            d, v = ra, val.get(rs)
        elif op == 14 and ra and val.get(ra, 'x')[0] == 'a':
            d, v = rs, ('a', val[ra][1] + s16(x & 0xFFFF))
        elif op == 32 and ra == 2:
            d, v = rs, ('g',)
        elif op in (14, 15, 32, 33, 34, 40, 42, 58) and not (op == 58 and ra == 1):
            d = rs
            if op == 33:
                if val.get(ra, 'x')[0] == 'a':
                    val[ra] = ('a', val[ra][1] + s16(x & 0xFFFF))
                else:
                    val.pop(ra, None)
                if ra >= 14:
                    keep[ra] = val.get(ra)
        elif op in (20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31) and not (op == 31 and (x >> 1 & 1023) in (0, 32, 467, 339, 151, 215, 407, 149)):
            d = ra if op != 31 or (x >> 1 & 1023) in (28, 444, 24, 536, 792, 824, 476, 316, 922, 954, 986) else rs
        if op in (37, 39, 45) and ra != 1:                 # stwu, stbu, sthu
            val[ra] = ('a', val[ra][1] + s16(x & 0xFFFF)) if val.get(ra, 'x')[0] == 'a' else None
            if ra >= 14:
                keep[ra] = val[ra]
            if not val[ra]:
                del val[ra]
        if d is None:
            continue
        if d >= 14 and d in keep and keep[d] != v:
            keep[d] = None
        elif d >= 14:
            keep.setdefault(d, v)
        val.pop(d, None)
        if v:
            val[d] = v
    regs = {r: v for r, v in keep.items() if v}
    regs[31 + 1] = None
    k = dict(calls)
    out, closes = [], []
    cond = None
    exc = {3}
    text = lambda v: (f'(char*)this + {v[1]}' if v[1] else 'this') if v[0] == 'a' else str(v[1])
    if every:
        return regs, w, start, ends, k
    i = start + 1
    while i < ends[0]:
        while closes and closes[-1] == i:
            out.append('}')
            closes.pop()
        x = w[i]
        op, rs, ra, rb = x >> 26, x >> 21 & 31, x >> 16 & 31, x >> 11 & 31
        i += 1
        if x in (NOP, TOC_RESTORE):
            continue
        if op == 18 and x & 3 == 1:
            callee = branch_target(address + 4 * (i - 1), x)
            args = []
            for r in range(3, 11):
                if not regs.get(r) or r in exc:
                    break
                args.append(regs[r])
            if callee == address:
                return None
            stub = w[i] not in (NOP, TOC_RESTORE)
            if any(a[0] == 'g' for a in args):
                return None
            ts = ['int' if a[0] == 'i' else 'void*' for a in args]
            if callee in k:
                ts = k[callee][1]
                if len(ts) > len(args) or any(t.startswith(('bv_', 'float', 'double')) for t in ts):
                    return None
            else:
                k[callee] = ('void', ts, stub)
            name = f'{"stub" if stub else "fn"}_{callee:08x}'
            out.append(f'{name}({", ".join(f"({t})({text(a)})" for t, a in zip(ts, args))});')
            for r in range(0, 14):
                regs.pop(r, None)
            exc = {r for r in exc if r >= 14}
            continue
        if op == 31 and (x >> 1 & 1023) == 444 and rs == rb or op == 30 and x & 0xFFFF == 0x0020:
            if rs in exc:
                exc.add(ra)
                regs.pop(ra, None)
                continue
            if not regs.get(rs):
                return None
            regs[ra] = regs[rs]
        elif op == 14 and ra == 0:
            regs[rs] = ('i', s16(x & 0xFFFF))
        elif op == 14 and regs.get(ra) and regs[ra][0] == 'a':
            regs[rs] = ('a', regs[ra][1] + s16(x & 0xFFFF))
        elif op == 32 and ra == 2:
            regs[rs] = ('g',)
        elif op == 32 and regs.get(ra) and regs[ra][0] in 'av':
            regs[rs] = ('v', f'FIELD(u32, {text(regs[ra])}, {s16(x & 0xFFFF)})')
        elif op == 36 and regs.get(ra) and regs[ra][0] in 'av' and regs.get(rs):
            v = regs[rs]
            out.append(f'FIELD({"void*" if v[0] == "g" else "u32"}, {text(regs[ra])}, {s16(x & 0xFFFF)}) = '
                       f'({"void*" if v[0] == "g" else "u32"})({"@" if v[0] == "g" else text(v)});')
        elif op == 11 and x & 0xFFFF == 0 and regs.get(ra):
            cond = text(regs[ra])
        elif op == 16 and cond and x & 3 == 0 and (x >> 21 & 31) in (12, 13, 14, 15) and (x >> 16 & 3) == 2:
            to = i - 1 + (s16(x & 0xFFFC) >> 2)
            if not i <= to <= ends[0] or closes and to > closes[-1]:
                return None
            out.append(f'if ({cond}) {{')
            closes.append(to)
        else:
            return None
        if op in (14, 30, 31, 32):
            exc.discard(rs if op in (14, 32) else ra)
    # the exception's own move back to r3 sits before the call: close there
    out += ['}'] * len(closes)
    return ' '.join(out), k


def member_objects(decls, code, calls, address):
    """[(decls, code, calls)]: a destructor that releases a member whose own
    destructor releases it again, which only the landing pad shows (after the
    first release the test folds, fn_00537cb4): a local object with the pad
    as its destructor around the whole body."""
    if ' g_;' in code or ' g_(' in code or '//base' in code:
        return []
    pad = _pad_text(address, calls)
    if pad is None or '@' in pad[0] or not pad[0]:
        return []
    dtor, k = pad
    lines = code.split('\n')
    head = lines[0]
    if head[head.index('(') + 1:head.rindex(')')] in ('void', '') or '[' in head:
        return []
    a0 = re.search(r'(\w+)$', head[head.index('(') + 1:head.rindex(')')].split(',')[0]).group(1)
    text = '\n'.join(lines)
    # `else` arms that only set the value of a result nobody needs
    text = re.sub(r'\n( *)\} else \{\n *v\d+ = [^\n]*\n *\}', r'\n\1}', text)
    text = re.sub(r'\n *v\d+ = \(\w+\*?\)\([tv]\d+\);(?=\n *\})', '', text)
    out = []
    for c in dict.fromkeys((text, code)):
        lines = c.split('\n')
        first = 1
        while first < len(lines) and re.match(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?(?: __attribute__.*)?;$', lines[first]):
            first += 1
        end = max(n for n, x in enumerate(lines) if x == '}')
        st = _statements(lines, first, end)
        ret = st and re.match(r'    return\b', lines[st[-1][0]])
        name = f'cu_{address:08x}_m'
        # one member only: the object is that member, and the body reaches it so too
        offs = set(re.findall(r'\(char\*\)this \+ (\d+)', dtor)) if not re.search(r'(?<!\(char\*\))\bthis\b', dtor) else set()
        off = int(offs.pop()) if len(offs) == 1 else 0
        inner = dtor.replace(f'(char*)this + {off}', 'this') if off else dtor
        me = f'((char*)({a0}) + {off})' if off else f'({a0})'
        same = '\n'.join(lines)
        same = re.sub(rf'\(\(u32\*\)\(&{a0}->f_{off:x}\)\)\[0\]', f'{a0}->f_{off:x}', same)
        same = re.sub(rf'\b{a0}->f_{off:x}\b(?!->)', 'FIELD(u32, g_.self, 0)', same)
        for whole, body0 in (('void*', '\n'.join(lines)), ('int', '\n'.join(lines)), ('void*', same), ('int', same)):
            lines_ = body0.split('\n')
            decl = (f'struct {name} {{ {whole} self; {name}({whole} p) : self(p) {{}} '
                    f'~{name}() {{ {re.sub(chr(92) + "bthis" + chr(92) + "b", "self", inner)} }} }};')
            for at in [first] + ([b for a, b in st[:3]] if body0 != same else []):
                body = lines_[1:at] + [f'    {name} g_(({whole}){me});'] + lines_[at:]
                out.append((list(decls) + [decl], '\n'.join([head] + body), dict(k)))
                if ret and at < st[-1][0]:
                    out.append((list(decls) + [decl], '\n'.join([re.sub(r'^\S+(?: long)? (?=fn_)', 'void ', head)] + body[:st[-1][0]] + lines_[end:]), dict(k)))
    return out


def virtual_dtors(decls, code, calls, address):
    """[(decls, code, calls)]: a destructor that sets the vtable and releases
    a member whose own destructor the landing pad runs, marked for
    lift.render_dtor (fn_00537cb4)."""
    if ' g_' in code.split('{', 1)[1].split('(')[0] or '//base' in code:
        return []
    pad = _pad_text(address, calls)
    if pad is None or '@' in pad[0] or not pad[0]:
        return []
    dtor, k = pad
    offs = set(re.findall(r'\(char\*\)this \+ (\d+)', dtor))
    if re.search(r'(?<!\(char\*\))\bthis\b', dtor) or not offs:
        return []
    off = min(map(int, offs))
    dtor = re.sub(r'\(char\*\)this \+ (\d+)', lambda m: 'this' if int(m.group(1)) == off else f'(char*)this + {int(m.group(1)) - off}', dtor)
    head, *rest = code.split('\n')
    if head[head.index('(') + 1:head.rindex(')')] in ('void', ''):
        return []
    a0 = re.search(r'(\w+)$', head[head.index('(') + 1:head.rindex(')')].split(',')[0]).group(1)
    text = '\n'.join(rest)
    vt = re.search(rf'^    (?:{a0}->f_0|FIELD\(void\*, {a0}, 0\)) = \(void\*\)\(g_\w+\);\n', text, re.M)
    if not vt:
        return []
    text = text[:vt.start()] + text[vt.end():]
    text = re.sub(r'^    return [^\n]*;\n(?=\}$)', '', text, flags=re.M)
    if re.search(r'\breturn [^;]', text):
        return []
    text = re.sub(r'\n( *)\} else \{\n *v\d+ = [^\n]*\n *\}', r'\n\1}', text)
    text = re.sub(r'\n *v\d+ = \(\w+\*?\)\([tv]\d+\);(?=\n *\})', '', text)
    text = re.sub(rf'\(\(u32\*\)\(&{a0}->f_{off:x}\)\)\[0\]', f'{a0}->f_{off:x}', text)
    text = re.sub(rf'\b{a0}->f_{off:x}\b(?!->)', 'FIELD(u32, cu_m, 0)', text)
    text = re.sub(rf'FIELD\(u32, {a0}, {off}\)', 'FIELD(u32, cu_m, 0)', text)
    void = re.sub(r'^\S+(?: long)? (?=fn_)', 'void ', head)
    out = []
    dtor = dtor.replace('FIELD(u32, this, 0)', 'this->p')
    text = text.replace('FIELD(u32, cu_m, 0)', 'cu_m->p')
    ptr = lambda x: re.sub(r'\(int\)\((cu_m->p)\) != \(int\)\(0\)', r'\1', x).replace('->p = (u32)(0)', '->p = (void*)(0)')
    # the deleting destructor: the last call, on the object, is outside
    last = re.search(rf'^    (?:t\d+ = )?((?:fn|stub)_\w+\(\(void\*\)\({a0}\)(?:, .*)?\);)\n(?=\}}$)', text, re.M)
    for t, d in ((ptr(text), ptr(dtor)), (text, dtor)):
        for u in dict.fromkeys(re.sub(r'^    if \(.*cu_m->p.*\{\n(?:     .*\n)*    \}\n', x, t, flags=re.M) for x in ('    cu_m->rel();\n', '')):
            out.append((list(decls), '\n'.join([void, f'    //based {off} {d}', u]), dict(k)))
            if last:
                out.append((list(decls), '\n'.join([void, f'    //based {off} {d}', u.replace(last.group(0), f'    //after {last.group(1)}\n')]), dict(k)))
    return out[::-1]


def member_dtors(decls, code, calls, address):
    """[(decls, code, calls)]: a destructor whose last statements, each on one
    member (a call on its address, or `if (m) { free(m); m = 0; }`), are the
    members' own destructors, last member first, and the base's at offset 0:
    marked for lift.render_members (fn_002d850c). Landing pads then follow."""
    if ' g_' in code.split('{', 1)[1].split('(')[0] or '//base' in code or _pads(address) is None:
        return []
    decls = [d for d in decls if not d.startswith('struct guard_')]
    head, *rest = [x for x in code.split('\n') if not re.match(r' *(?:guard_[0-9a-f]{8} _g;|_g\.p = .*;)$', x)]
    inside = head[head.index('(') + 1:head.rindex(')')]
    if inside in ('void', '') or '[' in head:
        return []
    a0 = re.search(r'(\w+)$', inside.split(',')[0]).group(1)
    text = '\n'.join(rest)
    text = re.sub(r'\n( *)\} else \{\n *v\d+ = [^\n]*\n *\}', r'\n\1}', text)
    text = re.sub(r'\n *v\d+ = \(\w+\*?\)\([tv]\d+\);(?=\n *\})', '', text)
    text = re.sub(r'^    return [^\n]*;\n(?=\}$)', '', text, flags=re.M)
    text = re.sub(rf'\(\(u32\*\)\(&{a0}->f_([0-9a-f]+)\)\)\[0\]', rf'{a0}->f_\1', text)
    if re.search(r'\breturn [^;]|\bgoto\b', text):
        return []
    lines = [head] + text.split('\n')
    first = 1
    while first < len(lines) and re.match(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?(?: __attribute__.*)?;$', lines[first]) and not lines[first].startswith('    return'):
        first += 1
    end = max(n for n, x in enumerate(lines) if x == '}')
    st = _statements(lines, first, end)
    if st and lines[st[-1][0]].strip() == 'return;':
        st.pop()
    vt = [n for n, (a, b) in enumerate(st) if b == a + 1 and re.match(rf' *(?:{a0}->f_0|FIELD\(void\*, {a0}, 0\)) = \(void\*\)\(g_\w+\);$', lines[a])]
    flag = 'v' if vt else 'p'

    def member(a, b):
        """(offset, code on `this`) of a statement on one member, or None."""
        t = ' '.join(x.strip() for x in lines[a:b])
        t = re.sub(r'\bt\d+ = (?=(?:fn|stub)_)', '', t)
        off = set()
        def addr(m):
            off.add(int(m.group(1), 16))
            return 'this'
        def plus(m):
            off.add(int(m.group(1)))
            return 'this'
        u = re.sub(rf'\(&{a0}->f_([0-9a-f]+)\)', addr, t)
        u = re.sub(rf'\(char\*\){a0} \+ (\d+)', plus, u)
        u = re.sub(rf'\b{a0}->f_([0-9a-f]+)\b(?!->)', lambda m: (addr(m), 'this->p')[1], u)
        u = re.sub(rf'FIELD\(u32, {a0}, (\d+)\)', lambda m: (plus(m), 'this->p')[1], u)
        if not off and re.search(rf'\({a0}\)', u):
            off.add(0)
            u = re.sub(rf'\({a0}\)', '(this)', u)
        if len(off) != 1 or re.search(r'\b[atv]\d+\b', u) or not re.search(r'\b(?:fn|stub)_', u) or b > a + 1 and not t.startswith('if ('):
            return None
        return off.pop(), u

    out = []
    void = re.sub(r'^\S+(?: long)? (?=fn_)', 'void ', head)
    for cut in (0, 1):                                     # the deleting destructor's last call is outside
        rows = st[:len(st) - cut]
        after = ' '.join(x.strip() for x in lines[st[-1][0]:st[-1][1]]) if cut else ''
        if cut and (len(st) < 2 or not re.match(rf'(?:t\d+ = )?(?:fn|stub)_\w+\(\(\w+\*?\)\({a0}\)', after)):
            break
        after = re.sub(r'^t\d+ = ', '', after)
        chain, n = [], len(rows)
        while n and len(chain) < 12:
            n -= 1
            if n in vt:
                continue
            m = member(*rows[n])
            if m is None or chain and m[0] <= chain[-1][0]:
                break
            chain.append((*m, n))
        for take in range(len(chain), 0, -1):
            stop = chain[take - 1][2]
            left = [x for n, (a, b) in enumerate(st) if n < stop and n not in vt for x in lines[a:b]]
            mark = f'    //basem {flag}|' + '|'.join(f'{o}: {c}' for o, c, _ in chain[:take])
            new = [void] + lines[1:first] + left + [mark] + ([f'    //after {after}'] if cut else []) + lines[end:]
            new = '\n'.join(new)
            if 'this->p' in mark:                          # a pointer rather than an int
                ptr = re.sub(r'\(int\)\((this->p)\) != \(int\)\(0\)', r'\1', mark).replace('this->p = (u32)(0)', 'this->p = (void*)(0)')
                out.append((list(decls), new.replace(mark, ptr), dict(calls)))
            out.append((list(decls), new, dict(calls)))
    return out


def pad_layers(decls, code, calls, address):
    """[(decls, code, calls)]: member_dtors with empty classes around: each
    member inside one more class with an empty base, or the whole class with
    one, when the original ends in branches to its _Unwind_Resume call."""
    m = re.search(r'^    //base[mc] ([a-z]+)\|(.*)$', code, re.M)
    if not m or '+: ' in m.group(2):
        return []
    from lift import branch_target
    orig, functions = _PAD_SRC or (_pads(address), _PAD_SRC)[1]
    size = functions[address]
    if struct.unpack('>I', orig.read(address + size - 4, 4))[0] >> 26 != 18:
        return []
    flag, parts = m.group(1), m.group(2).split('|')
    n = len(parts)
    masks = [1 << i for i in range(n)] + [(1 << n) - 1] + [(1 << i) - 1 for i in range(2, n)] + [((1 << n) - 1) ^ (1 << i) for i in range(n)]
    out = []
    for e in ('', 'e') if 'e' not in flag else ('',):
        for mask in dict.fromkeys(([0] if e else []) + masks):
            new = '|'.join(re.sub(r'^(\d+): ', r'\1+: ', x) if mask >> i & 1 else x for i, x in enumerate(parts))
            out.append((list(decls), code.replace(m.group(0), f'{m.group(0)[:11]} {flag}{e}|{new}'), calls))
    return out[:40]


def _pad_dtors(address, calls):
    """({offset: destructor call on `this`}, calls) from all the function's
    landing pads: each call on the first parameter or an address in it."""
    from lift import NOP, TOC_RESTORE, UNWIND_RESUME, branch_target, s16
    got = _pad_text(address, calls, every=True)
    if got is None:
        return None
    saved, w, start, ends, k = got
    regs = dict(saved)
    out = {}
    for i in range(start + 1, len(w)):
        x = w[i]
        op, rs, ra, rb = x >> 26, x >> 21 & 31, x >> 16 & 31, x >> 11 & 31
        if x in (NOP, TOC_RESTORE):
            continue
        if op == 18 and x & 1:
            callee = branch_target(address + 4 * i, x)
            if callee not in UNWIND_RESUME and regs.get(3) and regs[3][0] == 'a':
                args = [regs[3]]
                while regs.get(3 + len(args)) and regs[3 + len(args)][0] == 'i':
                    args.append(regs[3 + len(args)])
                stub = w[i + 1] not in (NOP, TOC_RESTORE)
                ts = ['void*'] + ['int'] * (len(args) - 1)
                if callee in k:
                    ts = k[callee][1]
                    if not ts or len(ts) > len(args) or any(t.startswith(('bv_', 'float', 'double')) for t in ts):
                        return None
                else:
                    k[callee] = ('void', ts, stub)
                values = ['this'] + [str(v[1]) for v in args[1:]]
                out.setdefault(regs[3][1], f'{"stub" if stub else "fn"}_{callee:08x}({", ".join(f"({t})({v})" for t, v in zip(ts, values))});')
            regs = {r: v for r, v in regs.items() if r >= 14}
        elif op == 31 and (x >> 1 & 1023) == 444 and rs == rb or op == 30 and x & 0xFFFF == 0x0020:
            if ra < 14 or ra not in saved:
                regs[ra] = regs.get(rs)
        elif op == 14 and ra == 0:
            regs[rs] = ('i', s16(x & 0xFFFF))
        elif op == 14 and regs.get(ra) and regs[ra][0] == 'a':
            regs[rs] = ('a', regs[ra][1] + s16(x & 0xFFFF))
        elif op in (14, 32):
            regs.pop(rs, None)
    return out, k


def member_ctors(decls, code, calls, address):
    """[(decls, code, calls)]: a constructor that builds a base and members
    one after the other, whose landing pads destroy those built so far:
    marked for lift.render_ctors."""
    if ' g_' in code.split('{', 1)[1].split('(')[0] or '//base' in code or _pads(address) is None:
        return []
    pad = _pad_dtors(address, calls)
    if pad is None:
        return []
    dtors, k = pad
    # a base whose destructor only sets the vtable back
    one = _pad_text(address, calls)
    reset = one is not None and re.fullmatch(r'FIELD\(void\*, this, 0\) = \(void\*\)\(@\);', one[0]) is not None
    decls = [d for d in decls if not d.startswith('struct guard_')]
    lines = [x for x in code.split('\n') if not re.match(r' *(?:guard_[0-9a-f]{8} _g;|_g\.p = .*;)$', x)]
    head = lines[0]
    inside = head[head.index('(') + 1:head.rindex(')')]
    if inside in ('void', '') or '[' in head:
        return []
    a0 = re.search(r'(\w+)$', inside.split(',')[0]).group(1)
    first = 1
    while first < len(lines) and re.match(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?(?: __attribute__.*)?;$', lines[first]) and not lines[first].startswith('    return'):
        first += 1
    end = max(n for n, x in enumerate(lines) if x == '}')
    st = _statements(lines, first, end)
    ret = st.pop() if st and re.match(r'    return\b', lines[st[-1][0]]) else None
    if not st or re.search(r'\breturn\b|\bgoto\b', '\n'.join(lines[first:st[-1][1]])):
        return []
    vt = [n for n, (a, b) in enumerate(st) if b == a + 1 and re.match(rf' *(?:{a0}->f_0|FIELD\(void\*, {a0}, 0\)) = \(void\*\)\(g_\w+\);$', lines[a])]
    built = []                                             # (statement, offset, code on `this`)
    left = dict(dtors)
    for n, (a, b) in enumerate(st):
        t = ' '.join(x.strip() for x in lines[a:b])
        m = re.match(rf'(?:t\d+ = )?(?:\(void\*\)\()?(?:fn|stub)_\w+\(\(\w+\*?\)\((\(&{a0}->f_([0-9a-f]+)\)|{a0}|\(char\*\){a0} \+ (\d+))\)', t)
        if not m or b != a + 1:
            continue
        off = int(m.group(2), 16) if m.group(2) else int(m.group(3) or 0)
        if off in left:
            built.append((n, off, t[:m.start(1)] + 'this' + t[m.end(1):]))
            del left[off]
        elif off and re.match(r'(?:t\d+ = )?(?:fn|stub)_', t):
            built.append((n, off, t[:m.start(1)] + 'this' + t[m.end(1):]))   # an empty destructor (fn_008cb380)
            dtors.setdefault(off, '')
    tables = [m.group(1) for d in decls for m in [re.match(r'extern (?:const )?char (g_\w+)\[\];', d)] if m][::-1][:3]
    if reset and tables:
        built = [x for x in built if x[1]]
        first_vt = vt[0] if len(vt) > 1 else None
        text = lambda n: lines[st[n][0]].strip().replace(f'({a0})', '(this)').replace(f'{a0}->f_0', 'FIELD(void*, this, 0)').replace(f'FIELD(void*, {a0}, 0)', 'FIELD(void*, this, 0)')
        bases = [f'0: {text(first_vt) if first_vt is not None else ""} ~ FIELD(void*, this, 0) = (void*)({g});' for g in tables]
    else:
        bases, first_vt = [''], None
    if not built and not bases[0]:
        return []
    out = []
    void = re.sub(r'^\S+(?: long)? (?=fn_)', 'void ', head)
    heads = [(head, True)] if not ret or lines[ret[0]].strip() == 'return;' else [(void, False)]
    if ret and re.search(rf'[(]{a0}[)]+;$', lines[ret[0]]):
        heads.insert(0, (head, True))
    for flag in ('v', 'p') if vt else ('p',):
        for take, zero in ((take, zero) for take in range(len(built), -1 if bases[0] else 0, -1) for zero in bases if not (zero and flag == 'v')):
            chain = built[:take]
            if any(x[1] >= y[1] for x, y in zip(chain, chain[1:])):
                continue
            parts, at = [zero] if zero else [], 0
            for n, off, t in chain:
                before = [x.strip() for m2 in range(at, n) if not (flag == 'v' and m2 in vt) and not (zero and m2 == first_vt) for x in lines[st[m2][0]:st[m2][1]]]
                parts.append(f'{off}: {" ".join(before + [t])} ~ {dtors[off]}')
                at = n + 1
            if any('|' in x or ' ~ ' in x[:x.rindex(' ~ ')] for x in parts):
                continue
            body = [x for m2 in range(at, len(st)) if not (flag == 'v' and m2 in vt) and not (zero and m2 == first_vt) for x in lines[st[m2][0]:st[m2][1]]]
            for h, keep in heads:
                for e in ('', 'e'):
                    if e and (zero or not chain or chain[0][1] == 0):
                        continue
                    mark = f'    //basec {flag}{e}|' + '|'.join(parts)
                    tail = lines[ret[0]:] if ret and keep else lines[end:]
                    out.append((list(decls), '\n'.join([h] + lines[1:first] + [mark] + body + tail), dict(k)))
    return out[:80]


def vptr_stores(decls, code, calls, address):
    """[(decls, code, calls)]: vtable stores through an alias-set-0 pointer,
    as the compiler's own are: they stay in order with other stores and two
    in a row are both kept (fn_00647664)."""
    if 'vptr_t' in code or not re.search(r'= \(void\*\)\(g_\w+\);', code):
        return []
    c = re.sub(r'\b(\w+)->f_0 = \(void\*\)\((g_\w+)\);', r'*(vptr_t*)(\1) = (void*)(\2);', code)
    c = re.sub(r'FIELD\(void\*, (\w+), 0\) = \(void\*\)\((g_\w+)\);', r'*(vptr_t*)(\1) = (void*)(\2);', c)
    if c == code:
        return []
    return [(['typedef void* __attribute__((may_alias)) vptr_t;'] + [d for d in decls if 'vptr_t;' not in d], c, calls)]


HANDLES = {                                                # acquire: (release, takes the pointed-to word)
    '00032e9c': ('00032f00', True), '00b2df78': ('00b2decc', False)}


def handle_objects(decls, code, calls, address):
    """[(decls, code, calls)]: a copied reference (`if (x) acquire(*x)` ..
    `release(*x)`) as an object of a handle class, kept in a register
    (fn_0020c374) or passed by address (fn_001f4330)."""
    lines = code.split('\n')
    end = max((n for n, x in enumerate(lines) if x == '}'), default=0)
    out = []
    for acquire, (release, deref) in HANDLES.items():
        if f'fn_{acquire}(' not in code or f'fn_{release}(' not in code:
            continue
        for i in range(1, end):
            m = re.match(r'^( +)if \(\(int\)\((.*)\) != \(int\)\(0\)\) \{$', lines[i])
            if not m:
                continue
            pad, src = m.groups()
            j = next((n for n in range(i + 1, end) if lines[n].startswith(pad + '}')), None)
            if j is None or j > i + 5 or not any(f'fn_{acquire}(' in x for x in lines[i + 1:j]):
                continue
            start, var = i, None
            if lines[j] == pad + '} else {':
                k = next((n for n in range(j + 1, end) if lines[n] == pad + '}'), None)
                v = k == j + 2 and re.match(r' *(v\d+) = \(int\)\(0\);$', lines[j + 1])
                if not v:
                    continue
                var, after = v.group(1), k + 1
            else:
                after = j + 1
                v = re.match(rf'^{pad}(?:FIELD\((?:void\*|u32), &(l), (\d+)\)|(l)\.f_([0-9a-f]+)(?:\.\w+)?) = \((?:void\*|u32)\)\(.*\);$', lines[i - 1])
                if not v:
                    continue
                start = i - 1
            serial = len([d for d in decls if d.startswith('struct cu_')])
            obj, name = f'h{serial}_', f'cu_{address:08x}_h{serial}'
            rest = lines[after:end]
            # the releases: a call, or an `if` around one
            cut, last = [], None
            n = 0
            while n < len(rest):
                if re.match(rf'^ *(?:t\d+ = )?fn_{release}\(', rest[n]) and (var is None or re.search(rf'\b{var}\b', rest[n])):
                    if var is not None:
                        cut.append((n, n + 1))
                elif var is None and re.match(r'^ *if \(\(int\)\((?:l\.f_|FIELD\(\w+\*?, &l,)', rest[n]) and n + 1 < len(rest) and re.match(rf'^ *(?:t\d+ = )?fn_{release}\(', rest[n + 1]):
                    ind = re.match(r' *', rest[n]).group(0)
                    k = next((q for q in range(n + 1, len(rest)) if rest[q] == ind + '}'), None)
                    if k is not None:
                        cut.append((n, k + 1))
                        n = k
                n += 1
            if not cut:
                continue
            for x, y in cut[::-1]:
                del rest[x:y]
            at = cut[-1][0] - sum(y - x for x, y in cut[:-1])  # where the last release was
            text = '\n'.join(rest)
            if var is not None:
                text = re.sub(rf'FIELD\(u32, {var}, 0\)', f'*{obj}.p', text)
                text = re.sub(rf'\b{var}\b', f'{obj}.p', text)
            else:
                text = text.replace('(&l)', f'(&{obj})').replace('l.f_0', f'{obj}.p')
            rest = text.split('\n') if rest else []
            arg = '*p' if deref else 'p'
            ta = calls.get(int(acquire, 16), (None, ['u32']))[1][:1] or ['u32']
            tr = calls.get(int(release, 16), (None, ['u32']))[1][:1] or ['u32']
            k = dict(calls)
            for c, t in ((acquire, ta), (release, tr)):
                if len(calls.get(int(c, 16), (0, [0]))[1]) != 1:
                    k[int(c, 16)] = (calls[int(c, 16)][0], t, calls[int(c, 16)][2]) if int(c, 16) in calls else ('int', t, False)
            for test in (False, True):
                decl = (f'struct {name} {{ u32* p; {name}(u32* o) : p(o) {{ if (p) fn_{acquire}(({ta[0]})({arg})); }} '
                        f'~{name}() {{ {"if (p) " if test else ""}fn_{release}(({tr[0]})({arg})); }} }};')
                make = f'{pad}{name} {obj}((u32*)({src}));'
                fld = re.fullmatch(r'\w+->(\w+)(?:\.\w+)?', src)
                if fld and not re.search(rf'\* ?{fld.group(1)};', '\n'.join(decls)):  # tested as a pointer, so predicted as one (fn_00b64044)
                    make = f'{pad}{name} {obj}(*(u32**)&{src});'
                else:
                    make = re.sub(r'\(\(u32\*\)\(FIELD\((?:u32|int), ', '((u32*)(FIELD(u32*, ', make)
                tail = [x for x in rest[at:] if x.strip()]
                if not tail or len(tail) == 1 and tail[0].strip().startswith('return'):
                    new = lines[:start] + [make] + rest + lines[end:]
                else:
                    new = lines[:start] + [pad + '{', make] + rest[:at] + [pad + '}'] + rest[at:] + lines[end:]
                out.append((list(decls) + [decl], '\n'.join(new), k))
                if '\n'.join(rest).count(f'{obj}') == 1 and f'(&{obj})' in '\n'.join(rest):  # a temporary: f(H(x)) (fn_00b6c748)
                    q = next(n for n, x in enumerate(rest) if f'(&{obj})' in x)
                    temp = make.strip()[len(f'{name} {obj}('):-2]
                    line = rest[q].replace(f'(&{obj})', f'{name}({temp})')
                    d2 = decl[:-3] + ' operator void*() { return this; } };'
                    new = lines[:start] + rest[:q] + [line] + rest[q + 1:] + lines[end:]
                    out.append((list(decls) + [d2], '\n'.join(new), k))
                    c = re.match(r'^ +(\w+) = (.*);$', line)
                    if c and q + 1 < len(rest) and rest[q + 1].strip() == 'return;':     # and its value returned
                        new = lines[:start] + rest[:q] + [f'{pad}return (int)({c.group(2)});'] + rest[q + 2:] + lines[end:]
                        out.append((list(decls) + [d2], re.sub(r'^void ', 'int ', '\n'.join(new), count=1), k))
                if test:                               # `h = 0;` before the scope ends (fn_00b69768)
                    clear = [f'{pad}if ({obj}.p) {{ fn_{release}(({tr[0]})({arg.replace("p", obj + ".p")})); {obj}.p = 0; }}']
                    new = lines[:start] + [pad + '{', make] + rest[:at] + clear + [pad + '}'] + rest[at:] + lines[end:]
                    out.append((list(decls) + [decl], '\n'.join(new), k))
            break
    return out


PT_SET = re.compile(r'^ +FIELD\(([\w ]+\*?), &l, (\d+)\) = (.*);$')


def param_tables(decls, code, calls, address):
    """[(decls, code, calls)]: a table of 32-byte parameter records on the
    stack (name, type, a value 16 bytes in) and a 16-byte head, passed to one
    call, as an aggregate whose value member has constructors (fn_006b4480:
    GCC clears the array with stvx, then stores what the constructors set,
    the zeros too)."""
    lines = code.split('\n')
    size = re.search(r'^    char l\[(\d+)\]', code, re.M)
    if not size or (int(size.group(1)) - 16) % 32:
        return []
    n = (int(size.group(1)) - 16) // 32
    zero = lambda x: re.fullmatch(r'\(u32\)\(0\)', x)
    sets, first = {}, None
    rest = []
    for x in lines:
        m = PT_SET.match(x)
        if not m:
            rest.append(x)
            continue
        if first is None:
            first = len(rest)
        if m.group(1) == 'vec':
            if '{0, 0, 0, 0}' not in m.group(3):
                return []
            continue
        if int(m.group(2)) in sets:
            return []
        sets[int(m.group(2))] = m.group(3)
    head = [sets.pop(o, None) for o in (0, 4, 8, 12)]
    if n < 1 or None in head or not zero(head[2]) or not zero(head[3]):
        return []
    items = []
    for i in range(n):
        name, kind, value, a, b = (sets.pop(16 + 32 * i + o, None) for o in (0, 4, 16, 24, 28))
        if value is None or a is None or b is None or not zero(a) or not zero(b):
            return []
        name = re.sub(r'^\(\w+\*?\)', '(const char*)', name) if name else '0'
        kind = re.sub(r'^\(u16\)', '(short)', kind) if kind else '0'
        items.append(f'{{ {name}, {kind}, cu_{address:08x}_v({"" if zero(value) else re.sub(r"^.(?:void.|int|u32|u16|u8).(?=.)", "(u32)", value)}) }}')
    text = '\n'.join(rest)
    c = re.search(r'(stub_\w+|fn_\w+)\((?=[^\n]*\);$)', '\n'.join(rest[first:]), re.M)
    if sets or not c:
        return []
    from lift import callee_name
    call = c.group(1)
    key = next((k for k, v in calls.items() if callee_name(k, v[2]) == call), None)
    if key is None or text.count(call + '(') != 1:
        return []
    at = text.index(call + '(')
    args = _split_args(text[at + len(call) + 1:text.index('\n', at)][:-2])
    label = args[1] if len(args) > 1 else next((g for g in re.findall(r'\b(g_[0-9a-f]{8}_\d+)\b', '\n'.join(decls))[::-1] if g not in code), None)
    if not label:
        return []
    first_arg, t0 = (args[0], 'void*') if args else ('(int)(a0)', 'int')
    v = f'cu_{address:08x}_v'
    ds = [f'struct cu_{address:08x}_h {{ short k; u32 v; u32 a; u32 b; cu_{address:08x}_h(u32 x) {{ k = {head[0]}; v = x; a = 0; b = 0; }} }};',
          f'struct {v} {{ u32 v; u32 pad; u32 a; u32 b; {v}() {{ v = 0; a = 0; b = 0; }} {v}(u32 x) {{ v = x; a = 0; b = 0; }} }} __attribute__((aligned(16)));',
          f'struct cu_{address:08x}_e {{ const char* n; short t; {v} d; }};']
    k = dict(calls)
    k[key] = (calls[key][0], [t0, 'void*', 'void*', 'void*'], calls[key][2])
    text = text[:at] + f'{call}({first_arg}, (void*)({label}), (void*)(e_), (void*)(&h_));' + text[text.index('\n', at):]
    rest = [x for x in text.split('\n') if not re.match(r'^    char l\[', x)]
    rest[first - 1:first - 1] = [f'    cu_{address:08x}_h h_({head[1]});', f'    cu_{address:08x}_e e_[{n}] = {{ {", ".join(items)} }};']
    return [(list(decls) + ds, '\n'.join(rest), k)]


def tagged_values(decls, code, calls, address):
    """[(decls, code, calls)]: locals of a tagged value type (a word of type
    bits, then a union) whose destructor releases the object it holds: `if
    (t & 0x8000000) if (--o->n == 0) o->vf2()` before every return and in the
    landing pad (fn_009c1d7c)."""
    at = lambda k: rf'(?:l\.f_{k:x}(?:\.v_\w+)?|FIELD\(u32, &l, {k}\))'
    test = re.compile(r'if \(\(int\)\(\(u32\)\((?:l\.f_([0-9a-f]+)(?:\.v_\w+)?|FIELD\(u32, &l, (\d+)\))\) & 0x8000000\) != \(int\)\(0\)\) \{')
    offs = sorted({int(m.group(1), 16) if m.group(1) else int(m.group(2)) for m in test.finditer(code)})
    if not offs or 'struct cu_' in ''.join(decls):
        return []
    new = code
    for k in offs:
        t, o = at(k), at(k + 4)
        drop = (rf'^( *)if \(\(int\)\(\(u32\)\({t}\) & 0x8000000\) != \(int\)\(0\)\) \{{\n'
                rf' *FIELD\(u32, {o}, 4\) = \(u32\)\(FIELD\(u32, {o}, 4\) \+ -1\);\n')
        call = r' *(?:t\d+ = )?\(\(unk_\w+\*\)\(' + o + r'\)\)->vf2\(\);\n'
        early = drop + rf' *if \(\(int\)\(FIELD\(u32, {o}, 4\)\) != \(int\)\(0\)\) \{{\n *return[^\n]*;\n *\}}\n' + call + r'(?: *(return[^\n]*;)\n)?\1\}\n'
        nested = drop + rf' *if \(\(int\)\(FIELD\(u32, {o}, 4\)\) == \(int\)\(0\)\) \{{\n' + call + r' *\}\n\1\}\n'
        new = re.sub(nested, '', re.sub(early, '', new, flags=re.M), flags=re.M)
        if re.search(rf'\({t}\) & 0x8000000\) != ', new):
            return []
    name = f'cu_{address:08x}_v'
    for k in offs:
        g = f'g{k}_'
        new = re.sub(at(k + 4) + r'(?!\w)', f'{g}.i', re.sub(at(k) + r'(?!\w)', f'{g}.t', new))
        new = new.replace(f'(char*)&l + {k})', f'(char*)&{g})').replace(f'(&l.f_{k:x})', f'(&{g})')
        new = re.sub(rf'\(&{g}\.t\)', f'(&{g})', new)
        if k == 0:
            new = re.sub(r'\(&l\)', f'(&{g})', new)
    lines = new.split('\n')
    n = 1
    while n < len(lines) and re.match(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?(?: __attribute__.*)?;$', lines[n]) and not lines[n].startswith('    return'):
        n += 1
    if not re.search(r'\bl\b', '\n'.join(lines[n:])):
        lines[1:n] = [x for x in lines[1:n] if not re.search(r' l(?:\[\d+\])?(?: __attribute__.*)?;$', x)]
        n = next((q for q in range(1, len(lines)) if not re.match(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?;$', lines[q]) or lines[q].startswith('    return')), 1)
    obj = f'struct {name}o {{ virtual void a(); virtual void b(); virtual void rel(); int n; }};'
    val = (f'struct {name} {{ u32 t; union {{ {name}o* o; u32 i; void* v; float f; }}; '
           f'~{name}() {{ if (t & 0x8000000) {{ if (--o->n == 0) o->rel(); }} }} }};')
    out = []
    for order in dict.fromkeys((tuple(offs), tuple(offs[::-1]))):
        out.append((list(decls) + [obj, val], '\n'.join(lines[:n] + [f'    {name} g{k}_;' for k in order] + lines[n:]), calls))
    return out


def base_objects(decls, code, calls, address):
    """[(decls, code, calls)]: a constructor whose landing pad destroys what
    its first statements built: marked with a `//base` line that
    lift.render_base turns into a class with a base (fn_00939130, vtables
    fn_006698b4). The body stays plain for the other forms."""
    if ' g_' in code.split('{', 1)[1].split('(')[0] or '//base' in code:
        return []
    pad = _pad_text(address, calls)
    if pad is None:
        return []
    dtor, k = pad
    # the lifter's own guard for a pad that only stores or is empty
    decls = [d for d in decls if not d.startswith('struct guard_')]
    lines = [x for x in code.split('\n') if not re.match(r' *(?:guard_[0-9a-f]{8} _g;|_g\.p = .*;)$', x)]
    head = lines[0]
    if '(' not in head or head[head.index('(') + 1:head.rindex(')')] in ('void', '') or any(t in head for t in ('...', '[')):
        return []
    a0 = re.search(r'(\w+)$', head[head.index('(') + 1:head.rindex(')')].split(',')[0]).group(1)
    # declarations first (the guard's lines stood between them)
    dec = re.compile(r'^    (?:(?:unsigned |signed |long |vector )*\w+\*?) \w+(?:\[\d+\])?(?: __attribute__.*)?;$')
    first = 1
    while first < len(lines) and dec.match(lines[first]) and not lines[first].startswith('    return '):
        first += 1
    end = len(lines) - 1
    while end > 0 and lines[end] != '}':
        end -= 1
    st = _statements(lines, first, end)
    ret = st.pop() if st and re.match(r'    return\b', lines[st[-1][0]]) else None
    if not st or re.search(r'\breturn\b|\bgoto\b', '\n'.join(lines[first:st[-1][1]])):
        return []
    tables = [m.group(1) for d in decls for m in [re.match(r'extern (?:const )?char (g_\w+)\[\];', d)] if m][::-1][:3]
    if '@' in dtor and not tables:
        return []
    vt = [n for n, (a, b) in enumerate(st) if b == a + 1 and re.match(rf' *(?:{a0}->f_0|FIELD\(void\*, {a0}, 0\)) = \(void\*\)\(g_\w+\);$', lines[a])]
    orders = [lines]
    if vt and vt[-1] > 0:                                  # the compiler sets the vtable before the rest
        x = lines[st[vt[-1]][0]]
        n = next((n for n in range(vt[-1] - 1, -1, -1) if re.search(r'\b(?:fn|stub)_|\{$', '\n'.join(lines[st[n][0]:st[n][1]])) or n in vt), -1) + 1
        if n < vt[-1]:
            at = st[n][0]
            y = lines[:st[vt[-1]][0]] + lines[st[vt[-1]][1]:]
            orders.insert(0, y[:at] + [x] + y[at:])
    out = []
    heads = [(head, True)]
    if ret and not lines[ret[0]].strip() == 'return;':
        void = re.sub(r'^\S+(?: long)? (?=fn_)', 'void ', head)
        heads = [(void, False)] + ([(head, True)] if re.search(rf'[(]{a0}[)]+;$', lines[ret[0]]) else [])
    for body in orders:
        sb = _statements(body, first, st[-1][1])
        for cut in range(0, min(len(sb), 14)):
            at = sb[cut - 1][1] if cut else first
            one, two = '\n'.join(body[first:at]), '\n'.join(body[at:st[-1][1]])
            if not re.search(r'\b(?:fn|stub)_', two):
                break
            sets = set(re.findall(r'\b([tv]\d+) = ', one))
            if any(re.search(rf'\b{x}\b', two) for x in sets):
                continue
            offs = {int(x) for x in re.findall(r'\(char\*\)this \+ (\d+)', dtor)}
            if offs and '@' not in dtor and not re.search(r'(?<!\(char\*\))\bthis\b', dtor):
                off = min(offs)                            # the object is a member, not a base (fn_002312b0)
                inner = re.sub(r'\(char\*\)this \+ (\d+)', lambda m: 'this' if int(m.group(1)) == off else f'(char*)this + {int(m.group(1)) - off}', dtor)
                def field(m):
                    t = re.search(rf'([\w]+\*?) f_{m.group(1)};', '\n'.join(decls))
                    n = int(m.group(1), 16) - off
                    return m.group(0) if not t or n < 0 else f'FIELD({t.group(1)}, cu_m, {n})'
                mine = re.sub(rf'\b{a0}->f_([0-9a-f]+)\b', field, one)
                mine = re.sub(rf'\(char\*\){a0} \+ {off}\b', '(char*)cu_m', mine)
                for h, keep in heads:
                    tail = body[st[-1][1]:] if keep else body[ret[1]:]
                    out.append((list(decls), '\n'.join([h] + body[1:first] + mine.split('\n') * bool(mine) + [f'    //baseo {off} {inner}'] + body[at:st[-1][1]] + tail), dict(k)))
            for table in tables if '@' in dtor else ['']:
                for mark in ('base', 'baset'):
                    line = f'    //{mark} {dtor.replace("@", table)}'
                    for h, keep in heads:
                        tail = body[st[-1][1]:] if keep else body[ret[1]:]
                        out.append((list(decls), '\n'.join([h] + body[1:at] + [line] + body[at:st[-1][1]] + tail), dict(k)))
    return out[:160]
