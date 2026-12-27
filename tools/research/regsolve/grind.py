"""Small random edits to a nearly solved draft, ranked by ra.py's score.
  python tools/research/regsolve/grind.py SECONDS ADDR=SOURCE.cpp [...]
Writes build/instr/<addr>.grind.cpp (best so far). Only worth it once "wrong" is
0 or nearly: further out the score says little. Free: it runs on the CPU."""
import sys; sys.path[:0] = ['tools/research/regsolve']
from ra import *
import multiprocessing as mp, random, time
STMT = re.compile(r'^( +)(?!return|break|continue|goto|else)[^{}]*;$')
TYPES = ['int', 'u32', 'u16', 'short', 's64', 'u64', 'u8', 'long', 'bool']
def split(t, n):
    i = re.search(rf'(?m)^[a-z].*\bfn_{n}\(.*\{{', t).start(); j = t.index('\n}', i); return t[:i], t[i:j], t[j:]
def close(s, i):
    d = 0
    for k in range(i, len(s)):
        d += (s[k] == '(') - (s[k] == ')')
        if not d: return k
    return -1
def m_move(h, b, r):
    L_ = b.split('\n'); I = [i for i in range(1, len(L_)) if STMT.match(L_[i])]; i = r.choice(I); d = r.choice((-1, 1, -1, 1, -2, 2, 3, -3)); j = i + d
    if not 1 <= j < len(L_) or not all(STMT.match(x) for x in L_[min(i, j):max(i, j) + 1]): return
    L_.insert(j, L_.pop(i)); return h, '\n'.join(L_)
def m_ret(h, b, r):
    M = list(re.finditer(r'(?m)^(void\*?|int|u32) (?=fn_\w+\()', h))
    if M: m = r.choice(M); return h[:m.start()] + r.choice(['void', 'int', 'u32', 'void*', 'bool', 'u8']) + h[m.end() - 1:], b
def m_proto(h, b, r):
    M = [m for l in re.finditer(r'(?m)^\w+\*? (fn_\w+)\((.*)\);', h) for m in re.finditer(r'\b(int|u32|u16|u8|bool|s64|u64)\b', h[l.start(2):l.end(2)]) for m in [(l.start(2) + m.start(), l.start(2) + m.end())]]
    if M: m = r.choice(M); return h[:m[0]] + r.choice(TYPES) + h[m[1]:], b
def m_field(h, b, r):
    M = list(re.finditer(r'(?<=[{;] )(u32|int|u16|short|u8|char|bool)(?= f_\w+[;\[])|(?m:(?<=^    )(u32|int|u16|short|u8|char|bool)(?= f_\w+[;\[]))', h))
    if not M: return
    m = r.choice(M); g = next(g for g in (('u32', 'int'), ('u16', 'short'), ('u8', 'char', 'bool')) if m[0] in g); return h[:m.start()] + r.choice(g) + h[m.end():], b
def m_local(h, b, r):
    M = list(re.finditer(r'(?<=[ ;(])(int|u32|u16|short|s64|u64|u8|bool)(?= \w+( = |;))', b))
    if M: m = r.choice(M); return h, b[:m.start()] + r.choice(TYPES) + b[m.end():]
def m_cast(h, b, r):
    M = list(re.finditer(r'\((int|u32|u16|short|u8|s64|u64|long)\)(?=[\w(])', b))
    if M and r.random() < .6: m = r.choice(M); return h, b[:m.start()] + r.choice(['', '', '(int)', '(u32)', '(u16)', '(s64)']) + b[m.end():]
    M = list(re.finditer(r'(?<=[(,=+] )[a-z]\w*(?=(->|\.)\w+[,;) ]| [+-] )|(?<=, )[a-z]\w*(?=[,)])', b)); m = r.choice(M) if M else None
    if m: return h, b[:m.start()] + r.choice(['(int)', '(u32)', '(u16)', '(s64)']) + b[m.start():]
def m_plus(h, b, r):
    A = r'((?:\([\w*]+\))?\w[\w.>\[\]-]*(?:\([^()]*\))?)'; M = list(re.finditer(rf'(?<=[(,=] ){A} \+ {A}(?=[,;)])|(?<=\(){A} \+ {A}(?=[,;)])', b))
    if M: m = r.choice(M); x, y = [g for g in m.groups() if g]; return h, b[:m.start()] + f'{y} + {x}' + b[m.end():]
def m_temp(h, b, r):
    L_ = b.split('\n'); C = []
    for i, l in enumerate(L_):
        if i and STMT.match(l) and '(' in l:
            for m in re.finditer(r'(?<=[(] )?\b(fn_\w+)\(', l):
                k = close(l, m.end() - 1)
                if k > 0 and m.start() > len(l) - len(l.lstrip()): C.append((i, m.start(), k + 1))
            for m in re.finditer(r'(?<=, )[a-z]\w*(?:->|\.)[\w.>-]+(?=[,)])|(?<=\()[a-z]\w*->\w+(?=[,)])', l): C.append((i, m.start(), m.end()))
    if not C: return
    i, x, y = r.choice(C); l = L_[i]; n = next(f'r{k}' for k in range(99) if f'r{k}' not in b); e = l[x:y]; ind = l[:len(l) - len(l.lstrip())]
    L_[i:i + 1] = [f'{ind}__typeof__({e}) {n} = {e};', l[:x] + n + l[y:]]; return h, '\n'.join(L_)
def m_inline(h, b, r):
    L_ = b.split('\n'); C = []
    for i, l in enumerate(L_):
        m = re.match(r'^ +(?:__typeof__\(.*?\)|[\w ]+?\*?) (\w+) = (.*);$', l)
        if m and len(re.findall(rf'\b{m[1]}\b', b)) == 2: C.append((i, m[1], m[2]))
    if C: i, v, e = r.choice(C); L_.pop(i); return h, re.sub(rf'\b{v}\b', lambda _: e, '\n'.join(L_))
def m_scope(h, b, r):
    """a declaration split from its value, moved to the top"""
    L_ = b.split('\n'); C = [(i, m) for i, l in enumerate(L_) if (m := re.match(r'^( +)([\w]+\*?) (\w+) = (.*);$', l)) and m[2] not in ('return',)]
    if C: i, m = r.choice(C); L_[i] = f'{m[1]}{m[3]} = {m[4]};'; L_.insert(1, f'    {m[2]} {m[3]};'); return h, '\n'.join(L_)
def m_void(h, b, r):
    L_ = b.split('\n'); i = r.randrange(1, len(L_)); m = re.match(r'^( +)(if \()(.*)\) \{$', L_[i])
    if m: L_[i] = f'{m[1]}if (__builtin_expect(({m[3]}) != 0, {r.randrange(2)})) {{'; return h, '\n'.join(L_)
MUT = [(m_move, 6), (m_ret, 2), (m_proto, 2), (m_field, 2), (m_local, 3), (m_cast, 3), (m_plus, 2), (m_temp, 3), (m_inline, 2), (m_scope, 2), (m_void, 1)]
def mutate(t, n, r):
    h, b, e = split(t, n); f, w = zip(*MUT); did = 0
    for _ in range(12):
        try: v = r.choices(f, w)[0](h, b, r)
        except (IndexError, ValueError): v = None
        if v: h, b = v; did += 1
        if did and r.random() < .55: break
    return h + b + e
def score(t):
    n, r = t
    if 'o' not in r or 't' not in r: return None
    try: m = measure(int(n, 16), r)
    except Exception: return None
    return 4 * m['shape'] + 2 * m['moved'] + m['regs'], (m['shape'], m['moved'], m['regs'])
def main():
    T = time.time() + float(sys.argv[1]); D = {}; rnd = random.Random(int(os.environ.get('WKC2_RAND_SEED', 1)))
    for x in sys.argv[2:]:
        n, f = x.split('='); t = Path(f).read_text(encoding='utf8'); D[n] = dict(pool={t: None}, seen={t}, fl=P.flags_at(int(n, 16)), best=None, tried=0)
    with mp.Pool(JOBS) as pool:
        for n, d in D.items():
            for t in d['pool']: d['pool'][t], d['best'] = score((n, run([(t, d['fl'], {})])[0]))
            print(n, 'starts at', '/'.join(map(str, d['best'])), flush=True); d['c'] = min(d['pool'].values())
        while time.time() < T and any(d['c'] for d in D.values()):
            J = []
            for n, d in D.items():
                if not d['c']: continue
                S = sorted(d['pool'], key=d['pool'].get); d['pool'] = {t: d['pool'][t] for t in S[:24]}; S = S[:24]
                for _ in range(1400 // len(D)):
                    try: t = mutate(S[min(int(rnd.expovariate(.25)), len(S) - 1)], n, rnd)
                    except Exception: continue
                    if t not in d['seen']: d['seen'].add(t); J.append((n, t))
            R = run([(t, D[n]['fl'], {}) for n, t in J])
            for (n, t), s in zip(J, pool.map(score, [(n, r) for (n, _), r in zip(J, R)], chunksize=8)):
                d = D[n]; d['tried'] += 1
                if s is None: continue
                if s[0] <= d['c'] + 3: d['pool'][t] = s[0]
                if s[0] < d['c']:
                    d['c'], d['best'] = s; Path(f'build/instr/{n}.grind.cpp').write_text(t, encoding='utf8', newline='\n'); print(n, '/'.join(map(str, s[1])), f"after {d['tried']}", flush=True)
    for n, d in D.items(): print(n, 'ends at', '/'.join(map(str, d['best'])), d['tried'], 'tried')
if __name__ == '__main__': main()
