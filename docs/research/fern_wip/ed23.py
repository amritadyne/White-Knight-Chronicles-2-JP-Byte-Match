p='tools/lift.py'; s=open(p).read()
new=r'''def alloca_frame(words):
    """The words of a function that calls alloca (`stdux r0,r1,rN` moves the
    stack pointer, r31 keeps the frame), as of one with a plain frame: r31's
    accesses from r1, the epilogue's back chain gone, the size's rounding
    undone, and the address of the memory as the pseudo word 1 << 26 |
    rT << 21 | rSize << 16 | offset, which step turns into __builtin_alloca.
    None when the function has none or the shape is another."""
    n = len(words)
    at = [i for i, w in enumerate(words) if w >> 26 == 31 and (w >> 1) & 0x3FF == 181 and (w >> 16) & 31 == 1]
    top = next((i for i, w in enumerate(words[:3]) if w >> 16 == 0xF821 and w & 3 == 1), None)
    if not at or top is None:
        return None
    size = -s16(words[top] & 0xFFFC)
    out, extra = list(words), {}
    fp = {(w >> 16) & 31 for w in words[:40] if w & 0xFC00FFFF == 0x7C000378 | 0 and False}
    fp = {(w >> 16) & 31 for w in words[:40] if w >> 26 == 31 and (w >> 1) & 0x3FF == 444 and (w >> 21) & 31 == 1 and (w >> 11) & 31 == 1}
    fp = {r for r in fp if r >= 14}

    def back(i, r):
        """The index of the word above i that sets r, in the same run."""
        for k in range(i - 1, max(-1, i - 40), -1):
            w = words[k]
            if w >> 26 in (16, 18, 19) and not w & 1:
                return None
            if w >> 26 in (14, 15, 32, 33, 34, 35, 40, 41, 58) and (w >> 21) & 31 == r:
                return k
            if w >> 26 in (20, 21, 24, 28, 30) and (w >> 16) & 31 == r:
                return k
            if w >> 26 == 31 and ((w >> 21) & 31 == r and (w >> 1) & 0x1FF in (104, 266, 40, 235) or (w >> 16) & 31 == r and (w >> 1) & 0x3FF in (444, 28, 24)):
                return k
        return None

    def moved(dst, src):
        return NOP if dst == src else 0x7C000378 | src << 21 | dst << 16 | src << 11
    for i in at:
        rb = (words[i] >> 11) & 31
        a = back(i, rb)
        if a is None or words[a] >> 26 != 31 or (words[a] >> 1) & 0x3FF != 104:
            return None
        r1 = (words[a] >> 16) & 31
        b = back(a, r1)
        if b is None or words[b] >> 26 != 30:
            return None
        r2 = (words[b] >> 21) & 31
        c = back(b, r2)
        if c is None:
            return None
        if words[c] >> 26 == 30:
            r3 = (words[c] >> 21) & 31
            d = back(c, r3)
        else:                                          # one rounding: rldicr rN,rN,0,59
            r3, d = r2, c
            c = None
        if d is None or words[d] >> 26 != 14 or words[d] & 0xFFFF != 30 and words[d] & 0xFFFF != 15:
            return None
        base = (words[d] >> 16) & 31
        out[d] = moved((words[d] >> 21) & 31, base) if base else 0x38000000 | words[d] & 0x03E00000
        if c is not None:
            out[c] = moved(r2, r3)
        out[b], out[a], out[i] = moved(r1, r2), moved(rb, r1), NOP
        chain = back(i, (words[i] >> 21) & 31)
        if chain is not None and words[chain] >> 26 == 58:
            out[chain] = NOP
        e = next((k for k in range(i + 1, min(n, i + 60)) if words[k] >> 26 == 14 and (words[k] >> 16) & 31 == 1), None)
        if e is None or any((w >> 21) & 31 == rb and w >> 26 in (14, 15, 32, 34, 58) for w in words[i + 1:e]):
            return None
        off = s16(words[e] & 0xFFFF) - LOCALS
        if not 0 <= off < 1024:
            return None
        out[e] = 1 << 26 | (words[e] >> 21 & 31) << 21 | rb << 16 | off
        extra[e] = True
    for i, w in enumerate(words):
        op, ra = w >> 26, (w >> 16) & 31
        if out[i] != w:
            continue
        if ra in fp and op == 31 and (w >> 1) & 0x3FF == 444 and (w >> 21) & 31 == 1:
            out[i] = NOP
        elif ra in fp and (op == 14 or 32 <= op <= 55 or op in (58, 62)):
            out[i] = w & ~(31 << 16) | 1 << 16
        elif op == 58 and ra == 1 and w & 0xFFFF == 0 and any(x >> 26 == 31 and (x >> 1) & 0x3FF == 444 and (x >> 16) & 31 == 1
                                                             for x in words[i:i + 14]):
            r = (w >> 21) & 31                         # the way out: ld r11,0(r1); ..; mr r1,r11
            out[i] = NOP
            for k in range(i + 1, min(n, i + 40)):
                x = words[k]
                if x >> 26 == 31 and (x >> 1) & 0x3FF == 444 and (x >> 16) & 31 == 1:
                    out[k] = 0x38210000 | size & 0xFFFF
                    break
                if (x >> 16) & 31 == r and (32 <= x >> 26 <= 55 or x >> 26 == 58):
                    low = x & 3 if x >> 26 == 58 else 0
                    out[k] = x & 0xFFE00000 | 1 << 16 | (s16(x & 0xFFFF) - low + size) & 0xFFFF | low
    return tuple(out)


'''
s=s.replace("def split_tests(words):",new+"def split_tests(words):",1)
s=s.replace("""    WHY = probe
    try:
        r = _lift_shapes(address, words, arity)
        if r is None and any(k.startswith(LAYOUT_FAILS)""","""    WHY = probe
    words = alloca_frame(words) or words
    try:
        r = _lift_shapes(address, words, arity)
        if r is None and any(k.startswith(LAYOUT_FAILS)""",1)
s=s.replace("""        if op in (10, 11):                                           # cmpli / cmpi
            l64 =""","""        if op == 1:                                                  # alloca_frame's pseudo word
            name = f'v{len(self.vars)}'
            self.vars.append(('void*', name))
            self.stmts.append(f'{name} = __builtin_alloca({self.reg(ra).text});')
            v = Value(name, 'void*')
            self.set(rt, Value(f'(char*){name} + {d}', 'void*') if d else v)
            return
        if op in (10, 11):                                           # cmpli / cmpi
            l64 =""",1)
s=s.replace("    fp = {(w >> 16) & 31 for w in words[:40] if w & 0xFC00FFFF == 0x7C000378 | 0 and False}\n","")
open(p,'w').write(s)
