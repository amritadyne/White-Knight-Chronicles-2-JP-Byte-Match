"""Score many versions of one function at once: var(address, {name: source}).
Each line: wrong / moved / registers as written, then with the original's registers forced."""
import sys; sys.path[:0] = ['tools/research/regsolve']
from ra import *
def var(n, V, show=8, keep=True):
    a = int(n, 16); fl = P.flags_at(a); T = {}
    F = {k: (fl, v) if isinstance(v, str) else v for k, v in V.items()}; K = list(F)
    e = {'WKC_FN': f'fn_{a:08x}'}; R = run([(F[k][1], F[k][0], e) for k in K], True); W = []
    for k, r in zip(K, R):
        if 'o' not in r: print(k, 'ERROR', ' '.join(re.findall(r'error: .*', r.get('e', '')))[:200]); continue
        m = measure(a, r); w, _, note = wants(a, r, m); T[k] = [m, m]; W.append((k, {p: c.most_common(1)[0][0] for p, c in w.items()}))
    R = run([(F[k][1], F[k][0], {**e, 'WKC_FORCE': ','.join(f'{p}:{h}' for p, h in list(w.items())[:250])}) for k, w in W])
    for (k, _), r in zip(W, R):
        if 'o' in r and 't' in r:
            m = measure(a, r)
            if total(m) < total(T[k][0]): T[k][1] = m
    f = lambda m: f"{m['shape']}/{m['moved']}/{m['regs']}"
    S = sorted(T, key=lambda k: (min(total(T[k][0]) + T[k][0]["shape"], 3 + total(T[k][1]) + T[k][1]["shape"]) if total(T[k][0]) else -1, k))
    for k in S[:show]: print(f"{n} {k:34} {f(T[k][0]):>12}  forced {f(T[k][1]):>12}  {len(T[k][0]['Y'])} of {len(T[k][0]['X'])}")
    if S and keep: Path(f'build/instr/{n}.best.cpp').write_text(F[S[0]][1], encoding='utf8', newline='\n')
    return S[0] if S else None
