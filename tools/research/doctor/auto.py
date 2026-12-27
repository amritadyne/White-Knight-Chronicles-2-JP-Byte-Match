"""The doctor's findings tried without an agent, on every unmatched function (not Havok):
one name per string or global, real strings, switch cases in another order, flags as bitfields.
  python tools/research/doctor/auto.py [N]           N functions at random (default: all)
  python tools/research/doctor/auto.py stack LIMIT   then permute.py's forms on the drafts that got closer (score up to LIMIT)
Writes build/doctor/auto/: MATCH sources, and scores.txt (address, before, after, forms)."""
import sys; sys.path[:0] = ['tools/research/doctor', 'tools', 'tools/research']
import bisect, itertools, json, multiprocessing as mp, os, random, re, struct, time
from collections import Counter
from pathlib import Path
OUT = Path('build/doctor/auto')

def switches(code):
    """[code with the first level of each switch's cases reordered]: ascending, descending, reversed"""
    L = code.split('\n'); out = {}
    for name in ('asc', 'desc', 'rev'):
        M, i, did = [], 0, False
        while i < len(L):
            m = re.match(r'( +)switch \(.*\) \{$', L[i])
            if not m: M.append(L[i]); i += 1; continue
            ind = m[1]; j = i + 1
            while L[j] != ind + '}': j += 1
            G, lab = [], True
            for l in L[i + 1:j]:
                is_l = bool(re.match(ind + r'(case -?\w+|default):', l))
                if is_l and (not G or not lab): G.append([])
                if not G: break
                G[-1].append(l); lab = is_l
            ends = lambda g: re.match(ind + r'    (break|return\b.*|goto .*|continue);$', g[-1])
            dflt = [g for g in G if any('default:' in l for l in g)]; rest = [g for g in G if g not in dflt]
            if G and len(rest) > 1 and all(ends(g) for g in G):
                key = lambda g: min(int(re.search(r'case (-?\w+)', l)[1], 0) for l in g if 'case ' in l)
                new = rest[::-1] if name == 'rev' else sorted(rest, key=key, reverse=name == 'desc')
                did |= new != rest; M += [L[i]] + [l for g in new + dflt for l in g] + [L[j]]
            else: M += L[i:j + 1]
            i = j + 1
        if did: out[name] = '\n'.join(M)
    return out

FLAG = re.compile(r'^( +)(\S.*) = \(u(8|16|32)\)\(\(u(?:8|16|32)\)\((.*)\) ([|&]) (0x[0-9a-f]+|\d+)\);$', re.M)
def flags(code):
    """(declarations, code) with single-bit |= and &= written as a bitfield's assignment, or None"""
    decl = {}
    def f(m):
        ind, x, w, y, op, k = m.groups(); w = int(w); k = int(k, 0) & (1 << w) - 1
        if x != y: return m[0]
        b = k if op == '|' else ~k & (1 << w) - 1
        if not b or b & b - 1: return m[0]
        hi = w - b.bit_length(); n = f'unk_bit{w}_{hi}'; lo = w - 1 - hi
        decl[n] = f'struct {n} {{ u{w} ' + (f'a : {hi}, ' if hi else '') + 'b : 1' + (f', c : {lo}' if lo else '') + '; };'
        return f'{ind}(({n}*)&({x}))->b = {int(op == "|")};'
    new = FLAG.sub(f, code); return (list(decl.values()), new) if decl else None

def string(p, O):
    try: b = O.read(p, 200).split(b'\0')[0]
    except Exception: return None
    if len(b) < 2 or not all(32 <= c < 127 or c in (9, 10) for c in b): return None
    return '"' + b.decode().replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\t', '\\t') + '"'

W = {}
def init():
    import lift as K
    from common import OPD, Original, load_functions
    O = Original(); F = load_functions(); b = O.read(*OPD); T = dict(struct.unpack_from('>II', b, i) for i in range(0, len(b) - 7, 8))
    W.update(K=K, O=O, F=F, T=T, TS=sorted(T), ar=K.arity_finder(O, F)); names = W['names'] = {}
    old = next(c for c in vars(K).values() if isinstance(c, type) and 'address_of_global' in vars(c))
    f0 = old.address_of_global
    def f(self, d):
        v = f0(self, d)
        g = self.globals.get(d) or self.globals.get((d, (self.toc_gens or {}).get(getattr(self, 'cur', None))))
        if g: names[g] = d
        return v
    old.address_of_global = f

def make(a, raw=False):
    K, O, F = W['K'], W['O'], W['F']; ws = struct.unpack(f'>{F[a] // 4}I', O.read(a, F[a])); R = []
    for alias in (True, False):
        K.TOC_RELOAD_ALIAS = alias; W['names'].clear()
        try: r = K.lift(a, ws, W['ar'])
        except Exception: r = None
        if r is None: return {} if raw else (a, None)
        R.append((r, dict(W['names'])))
    (d0, c0, k0), _ = R[0]; (d1, c1, k1), names = R[1]
    base = {'': (d0, c0, k0)}
    if (d1, c1) != (d0, c0): base['one'] = (d1, c1, k1)
    toc = W['T'].get(a) or W['T'][W['TS'][min(bisect.bisect(W['TS'], a), len(W['TS']) - 1)]]
    dl, cl, n = list(d1), c1, 0
    for g, off in names.items():
        e = f'extern char {g}[];'
        if e not in dl or not isinstance(off, int): continue
        try: s = string(struct.unpack('>I', O.read(toc + off, 4))[0], O)
        except Exception: s = None
        if s: dl.remove(e); cl = re.sub(r'\b%s\b' % g, lambda m: f'((char*){s})', cl); n += 1
    if n: base['str'] = (dl, cl, k1)
    V = {}
    for b, (d, c, k) in base.items():
        for sw, cs in [('', c), *switches(c).items()]:
            for fl, (dd, cf) in [('', (d, cs))] + ([('bit', (fz[0] + list(d), fz[1]))] if (fz := flags(cs)) else []):
                V['+'.join(x for x in (b, sw, fl) if x) or 'base'] = (dd, cf, k)
    if raw: return V
    V = {n: K.file_text([], k, [(a, d, c)]) for n, (d, c, k) in V.items()}
    return a, V if len(V) > 1 else {}

def stack(t):
    """the permuter's forms on top of the best draft of a function"""
    import permute as P
    a, form = t; V = make(a, True)
    if form not in V: return a, []
    d, c, k = V[form]; W['K'].TOC_RELOAD_ALIAS = True
    if not P._W: P._worker_init()
    P.lift = lambda *_: (d, c, k)
    try: _, calls, forms = P._forms((a, W['F'][a] > 1500))
    except Exception as e: return a, repr(e)
    X = []
    for f in forms:
        dd, cc = f[0], f[1]; kk = f[2] if len(f) > 2 else calls
        try: X.append(W['K'].file_text([], kk, [(a, dd, cc)]))
        except Exception: pass
    return a, list(dict.fromkeys(X))

def judge(t):
    import randperm as RP
    from check import reloc_masks
    from common import Object
    n, a, o = t; q = OUT / f'o{os.getpid()}.o'; q.write_bytes(o); obj = Object(q); F, O = W['F'], W['O']
    for f, sec, st, sz in obj.functions():
        if f == '.fn_%08x' % a: return n, a, RP.score(obj.section_bytes(sec)[st:st + sz], O.read(a, F[a]), reloc_masks(obj, sec, st, sz))[0]
    return n, a, None

def main2(limit):
    import permute as P
    from check import compile_texts
    t0 = time.time(); J = int(os.environ.get('WKC2_JOBS', os.cpu_count())); D = {}
    for l in (OUT / 'scores.txt').read_text().splitlines():
        a, b, n, form = l.split()
        if b != 'None' and 0 < int(n) < int(b) and int(n) <= limit: D[int(a, 16)] = (int(n), form)
    best = {a: v[0] for a, v in D.items()}; total = 0; err = Counter(); won = set()
    with mp.Pool(J, init) as pool:
        part = {}
        def flush():
            res = compile_texts(part, {k: P.flags_at(int(k[:8], 16)) for k in part})
            for n, a, s in pool.imap_unordered(judge, [(k, int(k[:8], 16), o) for k, o in res.items() if not isinstance(o, str)], chunksize=32):
                if s is not None and s < best[a]:
                    best[a] = s; (OUT / f'{a:08x}.cpp').write_text(part[n], encoding='utf-8', newline='\n')
                    if s == 0: won.add(a)
            part.clear()
        for a, X in pool.imap_unordered(stack, [(a, v[1]) for a, v in D.items()], chunksize=2):
            if isinstance(X, str): err[X[:80]] += 1; continue
            total += len(X); part.update({f'{a:08x}|{i}': x for i, x in enumerate(X)})
            if len(part) > 6000: flush()
        if part: flush()
    print(f'{len(D)} drafts, {total} variants: {len(won)} matched {" ".join("%08x" % a for a in sorted(won))}; {sum(best[a] < D[a][0] for a in D) - len(won)} closer; {time.time() - t0:.0f} s', dict(err.most_common(3)))

def main():
    import permute as P
    from check import compile_texts
    from common import load_functions
    OUT.mkdir(parents=True, exist_ok=True); t0 = time.time(); F = load_functions()
    M = {int(f['metadata']['virtualAddress']) for u in json.load(open('progress/report.json'))['units'] for f in u.get('functions', []) if f.get('fuzzyMatchPercent', 0) >= 100}
    A = [a for a in F if a not in M and not 0xc80000 <= a < 0x1000000 and F[a] <= 6000]
    if len(sys.argv) > 1: random.seed(7); A = random.sample(A, min(int(sys.argv[1]), len(A)))
    J = int(os.environ.get('WKC2_JOBS', os.cpu_count())); S = {}; T = {}; lifted = 0
    with mp.Pool(J, init) as pool:
        for a, V in pool.imap_unordered(make, A, chunksize=8):
            if V is None: continue
            lifted += 1
            for n, x in V.items(): T[f'{a:08x}|{n}'] = x
        print(f'{len(A)} functions, {lifted} lifted, {len({k[:8] for k in T})} with a form, {len(T)} variants, {time.time() - t0:.0f} s', flush=True)
        K = sorted(T)
        for i in range(0, len(K), 6000):
            part = {k: T[k] for k in K[i:i + 6000]}
            res = compile_texts(part, {k: P.flags_at(int(k[:8], 16)) for k in part})
            for n, a, s in pool.imap_unordered(judge, [(k, int(k[:8], 16), o) for k, o in res.items() if not isinstance(o, str)], chunksize=32):
                if s is not None: S.setdefault(a, {})[n[9:]] = s
    won, up, lines = Counter(), Counter(), []
    for a, r in sorted(S.items()):
        b = r.get('base'); n = min(r, key=lambda k: (r[k], len(k))); lines.append(f'{a:08x} {b} {r[n]} {n}')
        if b is None: continue
        if r[n] == 0: won[n] += b != 0; (OUT / f'{a:08x}.cpp').write_text(T[f'{a:08x}|{n}'], encoding='utf-8', newline='\n')
        elif r[n] < b: up[n] += 1
    (OUT / 'scores.txt').write_text('\n'.join(lines) + '\n')
    print(f'{sum(won.values())} matched {dict(won)}; {sum(up.values())} closer {dict(up)}; {time.time() - t0:.0f} s')

if __name__ == '__main__': main2(int(sys.argv[2])) if sys.argv[1:2] == ['stack'] else main()
