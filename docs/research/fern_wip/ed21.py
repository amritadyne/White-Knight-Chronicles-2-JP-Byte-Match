p='tools/lift.py'; s=open(p).read()
new=r'''def unpeeled_tests(words):
    """words with the first test of a loop, which GCC repeats before it
    (`test; bc X; H: step; test; bcn H; X:`), taken away: the loop is
    entered at its own test (fn_005b48b8: a list whose first element is
    looked at before the loop). None when there is no such loop."""
    new = {}
    for p in range(1, len(words) - 1):
        x = words[p]
        if x >> 26 != 16 or (x >> 21) & 0x14 not in (4, 12) or p in new:
            continue
        to, h = _branch_t(p, x), p + 1
        if to is None or to <= h:
            continue
        best = None
        for q in range(h, min(len(words), h + 400)):
            y = words[q]
            if y >> 26 == 16 and _branch_t(q, y) == h and (y >> 16) & 0x1F == (x >> 16) & 0x1F \
                    and (y >> 21) & 0x1C == (x >> 21) & 0x1C ^ 8 and to > q:
                k = 0
                while p - 1 - k >= 0 and q - 1 - k >= h and words[p - 1 - k] == words[q - 1 - k] \
                        and words[p - 1 - k] >> 26 not in (16, 18, 19) and p - 1 - k not in new:
                    k += 1
                if k and (best is None or k > best[1]):
                    best = q, k
        if best:
            q, k = best
            for i in range(p - k, p + 1):
                new[i] = []
            new[p - k] = [(p - k, 0x48000000, q - k, True)]
            for i in range(p - k + 1, p + 1):
                new[i] = [(i, 0x48000000, q - k + (i - p + k), True)] if any(_branch_t(z, w) == i for z, w in enumerate(words)) else []
    if not new:
        return None
    code = []
    for i, x in enumerate(words):
        code += new.get(i, [(i, x, _branch_t(i, x), True)])
    return _rebuilt(words, code)


'''
s=s.replace("def register_counters(words):",new+"def register_counters(words):",1)
open(p,'w').write(s)
