p='tools/lift.py'; s=open(p).read()
new=r'''def _rebuilt(words, code):
    """The words of code: (old index, word, branch target as an old index or
    None, whether it stands for that old index). Relative branches and calls
    keep their targets."""
    at = {}
    for k, (i, x, t, mine) in enumerate(code):
        if mine:
            at.setdefault(i, k)
    at[len(words)] = len(code)
    out = []
    for k, (i, x, t, mine) in enumerate(code):
        if t is not None and t in at:
            d = 4 * (at[t] - k)
            x = x & 0xFFFF0003 | d & 0xFFFC if x >> 26 == 16 else x & 0xFC000003 | d & 0x3FFFFFC
        elif x >> 26 == 18 and not x & 2:              # a call or a tail call: the same target from here
            x = x & 0xFC000003 | (branch_target(0, x) + 4 * (i - k)) & 0x3FFFFFC
        out.append(x)
    return tuple(out)


def unpeeled(words):
    """words with the first test of a counted search put back into its loop.
    GCC takes the first pass out: test0; mtctr n; b M; H: test; M: step;
    bdnz H. Entering at H instead, with the step run backwards and forwards
    once (so that registers it derives are set), tests all n; the branch out
    of test0 is dropped (fn_0028121c, fn_00aaaee8). None if there is none."""
    if any(x >> 26 == 19 and (x >> 1) & 0x3FF == 528 and x != 0x4E800421 for x in words):
        return None
    new = {}
    for i, x in enumerate(words):
        if x & 0xFC1FFFFF != 0x7C0903A6:
            continue
        j = next((k for k in range(i + 1, min(i + 6, len(words))) if _branch_t(k, words[k]) is not None), None)
        if j is None or words[j] >> 26 != 18:
            continue
        m, h = _branch_t(j, words[j]), j + 1
        l = next((k for k in range(m, min(m + 24, len(words))) if words[k] >> 26 in (16, 18, 19)), None) if m > h else None
        if l is None or words[l] >> 26 != 16 or (words[l] >> 21) & 0x16 != 0x10 or _branch_t(l, words[l]) != h:
            continue
        outs = [k for k in range(h, m) if words[k] >> 26 == 16 and not h <= _branch_t(k, words[k]) <= l]
        if not outs:
            continue
        # the step backwards, then forwards
        steps = [w for w in words[m:l] if w >> 26 == 14 and (w >> 21) & 31 == (w >> 16) & 31]
        update = [w for w in words[h:m] if w >> 26 in (33, 35, 41, 43, 49, 51, 37, 39, 45)]
        if len({(w >> 16) & 31 for w in steps + update}) != len(steps + update):
            continue
        back = []
        for w in steps + update:
            r = (w >> 16) & 31
            back.append(0x38000000 | r << 21 | r << 16 | -s16(w & 0xFFFF) & 0xFFFF)
        # the copies of the tests: the last branches before the loop, same kind
        firsts, k = [], i
        for o in outs[::-1]:
            k = next((q for q in range(k - 1, max(-1, i - 40), -1) if words[q] >> 26 == 16 and
                      (words[q] >> 16) & 0x3E3 == (words[o] >> 16) & 0x3E3 and _branch_t(q, words[q]) is not None), None)
            if k is None:
                break
            firsts.append(k)
        if len(firsts) != len(outs):
            continue
        new[j] = [(j, w, None, n == 0) for n, w in enumerate(back + list(words[m:l]))]
        if not new[j]:
            new[j] = [(j, NOP, None, True)]
        for q in firsts:
            new[q] = [(q, NOP, None, True)]
    if not new:
        return None
    code = []
    for i, x in enumerate(words):
        code += new.get(i, [(i, x, _branch_t(i, x), True)])
    return _rebuilt(words, code)


'''
s=s.replace("def register_counters(words):",new+"def register_counters(words):",1)
old="            ws = register_counters(words)\n"
assert s.count(old)==1
i=s.index(old); 
s=s[:i]+'''            ws = unpeeled(words)
            for w2 in (ws, ws and relayout(ws)):
                if r is None and w2 is not None:
                    WHY = Counter()
                    r = _lift_shapes(address, w2, arity)
'''+s[i:]
open(p,'w').write(s)
