p='tools/lift.py'; s=open(p).read()
new=r'''def _exit_kind(k, x):
    """(kind, condition) of a conditional way out at k: bc or bclr."""
    if x >> 26 == 16 and (x >> 21) & 0x14 in (0x04, 0x0C):
        return (x >> 16) & 0x1FF                       # condition, not the hint
    if x >> 26 == 19 and (x >> 1) & 0x3FF == 16 and (x >> 21) & 0x14 in (0x04, 0x0C):
        return (x >> 16) & 0x1FF
    return None


def _steps(run):
    """({register: step}) of the registers moved on by a constant once in
    run (addi rX,rX,k or a load or store with update), None if one moves
    twice."""
    out = {}
    for w in run:
        r = (w >> 16) & 31
        if w >> 26 == 14 and (w >> 21) & 31 == r or w >> 26 in (33, 35, 41, 43, 49, 51, 37, 39, 45):
            if r in out or r == 0:
                return None
            out[r] = s16(w & 0xFFFF)
    return out


def _unpeeled_tail(words):
    """unpeeled for the two layouts with a bdz: `mtctr n; test0; bdz X; H:
    step; test; bdnz H` (fn_00587a88) and `test0; mtctr n; L: step; bdz X;
    test; bc L`. {index: replacement code} for the first, None if neither."""
    new = {}
    for j, x in enumerate(words):
        if x >> 26 != 16 or (x >> 21) & 0x16 != 0x12:
            continue
        i = next((k for k in range(j - 1, max(-1, j - 24), -1) if words[k] & 0xFC1FFFFF == 0x7C0903A6), None)
        if i is None or any(words[k] >> 26 == 18 for k in range(i, j)):
            continue
        h = j + 1
        l = next((k for k in range(h, min(h + 60, len(words))) if words[k] >> 26 == 16 and _branch_t(k, words[k]) == h
                  and (words[k] >> 21) & 0x16 == 0x10), None)
        if l is not None:
            outs = [k for k in range(h, l) if _exit_kind(k, words[k]) is not None and not h <= (_branch_t(k, words[k]) or -1) <= l]
            firsts = [k for k in range(i, j) if _exit_kind(k, words[k]) is not None]
            steps = _steps(words[h:l])
            if not outs or steps is None or [_exit_kind(k, words[k]) for k in firsts] != [_exit_kind(k, words[k]) for k in outs]:
                continue
            for q in firsts:
                new[q] = [(q, NOP, None, True)]
            new[j] = [(j, 0x38000000 | r << 21 | r << 16 | -d & 0xFFFF, None, n == 0) for n, (r, d) in enumerate(steps.items())] or [(j, NOP, None, True)]
            continue
        # the step first: L: step; bdz X; test; bc L
        l = next((k for k in range(h, min(h + 60, len(words))) if words[k] >> 26 == 16 and (words[k] >> 21) & 0x14 in (4, 12)
                  and i < _branch_t(k, words[k]) <= j), None)
        if l is None:
            continue
        top = _branch_t(l, words[l])
        if any(_branch_t(k, words[k]) is not None or words[k] >> 26 == 19 for k in range(i, j)):
            continue
        q = next((k for k in range(i - 1, max(-1, i - 24), -1) if words[k] >> 26 == 16), None)
        steps = _steps(words[top:j])
        if q is None or not steps or (words[q] >> 16) & 0x1F != (words[l] >> 16) & 0x1F:
            continue
        early = {r for r in steps for n, y in enumerate(words[top:j]) if r in ((y >> 16) & 31, (y >> 11) & 31)
                 and not (y >> 26 == 14 and (y >> 21) & 31 == r) and not any(z >> 26 == 14 and (z >> 21) & 31 == r for z in words[top:top + n])}
        pre = [0x38000000 | r << 21 | r << 16 | -steps[r] & 0xFFFF for r in early]
        pre += [y for y in words[top:j] if not (y >> 26 == 14 and (y >> 21) & 31 == (y >> 16) & 31 and (y >> 16) & 31 not in early)]
        new[q] = [(q, NOP, None, True)]
        new[top] = [(top, w, None, False) for w in pre] + [(top, 0x48000000, h, False), (top, words[top], _branch_t(top, words[top]), True)]
    return new


'''
s=s.replace("def unpeeled(words):",new+"def unpeeled(words):",1)
i=s.index("def unpeeled(words):"); j=s.index("    code = []\n",i); f=s[i:j]
f=f.replace("    new = {}\n","    new = _unpeeled_tail(words)\n",1)
f=f.replace("outs = [k for k in range(h, m) if words[k] >> 26 == 16 and not h <= _branch_t(k, words[k]) <= l]","outs = [k for k in range(h, m) if _exit_kind(k, words[k]) is not None and not h <= (_branch_t(k, words[k]) or -1) <= l]")
f=f.replace('''if words[q] >> 26 == 16 and
                      (words[q] >> 16) & 0x3E3 == (words[o] >> 16) & 0x3E3 and _branch_t(q, words[q]) is not None), None)''','''if q not in new and
                      _exit_kind(q, words[q]) is not None and _exit_kind(q, words[q]) & 0x183 == _exit_kind(o, words[o]) & 0x183), None)''')
f=f.replace("        if j is None or words[j] >> 26 != 18:","        if j is None or words[j] >> 26 != 18 or j in new:")
s=s[:i]+f+s[j:]
open(p,'w').write(s)
