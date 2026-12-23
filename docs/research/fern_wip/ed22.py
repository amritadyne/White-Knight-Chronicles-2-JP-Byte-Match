p='tools/lift.py'; s=open(p).read()
new=r'''def _sets_field(x, f):
    """Whether the word x may set condition field f."""
    op = x >> 26
    if op in (10, 11) or op == 63 and (x >> 1) & 0x3FF in (0, 32) or op == 31 and (x >> 1) & 0x3FF in (0, 32):
        return (x >> 23) & 7 == f
    return f == 0 and (op in (13, 28, 29) or op in (20, 21, 23, 30, 31) and x & 1) or op == 19 and (x >> 1) & 0x3FF not in (16, 528, 150) \
        or f == 6 and op == 4 or op == 18 and x & 1


def split_tests(words):
    """words with a test that several paths share, each with its own compare
    (`cmpwi cr7,r4,2; ble cr6,L; cmpwi cr7,r4,782; ..; L: beq cr7,X`), given
    to every path: GCC merges the equal branches of a switch's tree
    (fn_002f26e0). None if there is none."""
    n = len(words)
    into = {}
    for i, x in enumerate(words):
        t = _branch_t(i, x) if x >> 26 in (16, 18) and not (x >> 26 == 18 and x & 1) else None
        if t is not None and 0 <= t < n:
            into.setdefault(t, []).append(i)
    new = {}
    for j, x in enumerate(words):
        if x >> 26 != 16 or (x >> 21) & 0x14 not in (4, 12) or j + 1 >= n:
            continue
        f, b = (x >> 18) & 7, j
        while b not in into and b > 0 and j - b < 3 and not _sets_field(words[b - 1], f) and words[b - 1] >> 26 not in (16, 18, 19):
            b -= 1
        if b not in into or any(_sets_field(w, f) for w in words[b:j]):
            continue
        copy = [(k, words[k], None, False) for k in range(b, j)] + [(j, x & 0xFFFF0003, _branch_t(j, x), False), (j, 0x48000000, j + 1, False)]
        for i in into[b]:
            y = words[i]
            if i >= b or i in new or y >> 26 == 16 and (y >> 21) & 0x14 not in (4, 12):
                continue
            new[i] = ([(i, y ^ (8 << 21), i + 1, True)] if y >> 26 == 16 else [])
            new[i] += [(k, w, t, m or not new[i] and q == 0) for q, (k, w, t, m) in enumerate(copy)]
            if y >> 26 != 16:
                new[i] = [(i, *new[i][0][1:3], True)] + [(k, w, t, False) for k, w, t, m in new[i][1:]]
    if not new:
        return None
    code = []
    for i, x in enumerate(words):
        code += new.get(i, [(i, x, _branch_t(i, x) if x >> 26 in (16, 18) else None, True)])
    return _rebuilt(words, code)


'''
s=s.replace("def register_counters(words):",new+"def register_counters(words):",1)
old="        if r is None and any(k.startswith(PEELED_FAILS) for k in probe):\n"
assert s.count(old)==1
s=s.replace(old,'''        if r is None and any(k.startswith('condition field never set') for k in probe):
            ws = split_tests(words)
            for w2 in (ws, ws and relayout(ws)):
                if r is None and w2 is not None:
                    WHY = Counter()
                    r = _lift_shapes(address, w2, arity)
'''+old)
open(p,'w').write(s)
