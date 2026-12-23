p='tools/lift.py'; s=open(p).read()
new=r'''def register_counters(words):
    """words with a loop counted in CTR counted in a free register instead:
    mtctr rX -> mr rF,rX; bdnz H -> addi rF,rF,-1; cmpwi cr5,rF,0; bne cr5,H
    (bdz likewise). For the loops the counted forms can't express: a search
    whose first test was peeled off and that is entered at its step
    (fn_0028121c). None if there is none, or no free register."""
    if any(x >> 26 == 19 and (x >> 1) & 0x3FF == 528 for x in words):
        return None                                    # bctr/bctrl: CTR is an address, or tables
    count = [i for i, x in enumerate(words) if x >> 26 == 16 and (x >> 21) & 0x16 in (0x10, 0x12)]
    sets = [i for i, x in enumerate(words) if x & 0xFC1FFFFF == 0x7C0903A6]
    if not count or not sets:
        return None
    used = {f for x in words for f in ((x >> 21) & 31, (x >> 16) & 31, (x >> 11) & 31)}
    free = [r for r in (12, 11, 10, 9, 8, 7, 6, 5, *range(30, 13, -1)) if r not in used]
    if not free or any(x >> 26 in (10, 11) and (x >> 23) & 7 == 5 for x in words):
        return None
    r, code, at = free[0], [], {}
    for i, x in enumerate(words):
        at[i] = len(code)
        if i in sets:
            code.append((i, 0x7C000378 | ((x >> 21) & 31) << 21 | r << 16 | ((x >> 21) & 31) << 11, None))
        elif i in count:
            code += [(i, 0x38000000 | r << 21 | r << 16 | 0xFFFF, None), (i, 0x2C000000 | 5 << 23 | r << 16, None)]
            zero = (x >> 21) & 0x16 == 0x12
            code.append((i, 0x40000000 | (12 if zero else 4) << 21 | 22 << 16, _branch_t(i, x)))
        else:
            code.append((i, x, _branch_t(i, x)))
    at[len(words)] = len(code)
    out = []
    for k, (i, x, t) in enumerate(code):
        if t is not None and t in at:
            d = 4 * (at[t] - k)
            x = x & 0xFFFF0003 | d & 0xFFFC if x >> 26 == 16 else x & 0xFC000003 | d & 0x3FFFFFC
        elif x >> 26 == 18 and not x & 2:              # a call or a tail call: the same target from here
            x = x & 0xFC000003 | (branch_target(0, x) + 4 * (i - k)) & 0x3FFFFFC
        out.append(x)
    return tuple(out)


'''
s=s.replace("def _falls_through(x):",new+"def _falls_through(x):",1)
old="        if r is None and any(w == 0x7C21016A for w in words[:12]):\n"
assert s.count(old)==1
s=s.replace(old,'''        if r is None and any(k.startswith(('bdnz that', 'bdz outside', 'counted loop without', 'induction variable not')) for k in probe):
            ws = register_counters(words)
            try:
                for GOTOS in (False, True):
                    for w2 in (ws, ws and relayout(ws)):
                        if r is None and w2 is not None:
                            WHY = Counter()
                            r = _lift_shapes(address, w2, arity)
            finally:
                GOTOS = False
            if WHY and ws is not None:
                probe = Counter({f'{k} (counter)': c for k, c in WHY.items()})
'''+old,1)
open(p,'w').write(s)
