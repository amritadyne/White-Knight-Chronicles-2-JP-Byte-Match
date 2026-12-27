"""What does each basic block DO, whatever registers and order it uses?
  python tools/research/doctor/logic.py ADDR [OBJ] [-v]     original against our object
A block's effects (stores, calls, branches, values left in registers that are read later) are
built as expressions, then paired off between both sides. Block-entry registers and stack slots are unified."""
import re, struct, sys, bisect
from difflib import SequenceMatcher
sys.path[:0] = ['tools', 'tools/research']
from common import Object, load_functions, load_symbols
from diff import instructions, objdump
_v = sys.argv; sys.argv = sys.argv[:1]
import asm
sys.argv = _v
F = load_functions(); SY = load_symbols()
COND = {'beq','bne','blt','bge','bgt','ble','bdnz','bdz','bso','bns','bun','bnu'}
def clean(s): return re.sub(r'\s+', ' ', re.sub(r'\s*[#<].*', '', s)).strip()

def load(insns, base, toc, sym):
    """[(op, operands, target index or None, note)]"""
    out = []
    for i, (hx, tx) in enumerate(insns):
        w = int(hx, 16); s = clean(tx); op, _, rest = s.partition(' '); op = op.rstrip('+-')
        ops = [x.strip() for x in rest.split(',')] if rest else []
        note = None; t = None
        p = w >> 26
        rel = re.search(r'<(\S+) (\S+)>', tx)
        if p == 18:
            d = ((w & 0x3fffffc) ^ 0x2000000) - 0x2000000
            if w & 1: note = sym(rel, base + 4 * i + d)
            elif rel: note = 'tail ' + sym(rel, 0)
            elif not 0 <= i + d // 4 < len(insns): note = 'tail ' + sym(rel, base + 4 * i + d)
            else: t = i + d // 4
        elif p == 16: t = i + (((w & 0xfffc) ^ 0x8000) - 0x8000) // 4
        elif '(r2)' in s and p in (48, 50): note = '?'
        elif '(r2)' in s and p in (32, 14, 58): note = toc(rel, ((w & 0xffff) ^ 0x8000) - 0x8000)
        if rel and note is None and ops and p not in (16, 18) and '(r2)' not in s: ops[-1] = re.sub(r'^-?\w+(?=\()|^-?\d+$', '?', ops[-1])
        out.append((op, ops, t, note, s))
    n = len(insns); i = 0
    while i < n:                                    # jump tables: words after bctr
        if out[i][0] == 'bctr':
            j = i + 1; T = []
            while j < n and j not in {i + 1 + x // 4 for x in T}:
                w = int(insns[j][0], 16)
                rel = re.search(r'\+0x([0-9a-f]+)', insns[j][1])
                T.append(w if w else 0); j += 1
                if T[-1] >= 4 * n or T[-1] & 3: T.pop(); j -= 1; break
            out[i] = out[i][:3] + (None, 'bctr'); pass
            for q in range(i + 1, j): out[q] = ('nop', [], None, None, 'nop')
            out[i] = ('bctr', [i + 1 + x // 4 for x in T], None, None, 'bctr'); i = j
        else: i += 1
    return out

def original(a):
    I = instructions(objdump(['-D', f'--start-address={a:#x}', f'--stop-address={a+F[a]:#x}', 'orig/EBOOT.elf']))
    tb = asm.T.get(a) or asm.T[asm.TS[min(bisect.bisect(asm.TS, a), len(asm.TS) - 1)]]
    def toc(rel, off):
        try: return '%08x' % struct.unpack('>I', asm.O.read(tb + off, 4))[0]
        except Exception: return '?'
    return load(I, a, toc, lambda rel, x: 'fn_%08x' % x)

def ours(a, obj):
    o = Object(obj); text = objdump(['-dr', obj])
    m = re.search(rf'^[0-9a-f]+ <\.fn_{a:08x}>:\n(.*?)(?:\n\n|\Z)', text, re.S | re.M)
    slots = {off: s for sec, rs in o.relocations.items() if o.sections[sec]['name'] == '.toc' for off, _, s in rs}
    def name(s):
        if isinstance(s, int): s = o.symbols[s]['name']
        s = s['name'] if isinstance(s, dict) else str(s)
        if s in SY: return '%08x' % SY[s]
        g = re.search(r'([0-9a-f]{8})', s); return g[1] if g and int(g[1], 16) != a else '?'
    def toc(rel, off):
        g = re.search(r'\.toc\+0x([0-9a-f]+)', rel[2]) if rel else None
        if rel and (g or rel[2] == '.toc'):
            s = slots.get(int(g[1], 16) if g else 0); return name(s) if s is not None else '?'
        return '?'
    return load(instructions(m[1]), 0, toc, lambda rel, x: re.sub(r'^\.(?:stub_(?=[0-9a-f]{8}))?(?:fn_)?([0-9a-f]{8})(_\d+)?$', r'fn_\1', rel[2]).lstrip('.') if rel else '?')

REG = re.compile(r'^(r|f|v|cr)\d+$|^(ctr|lr)$')
def blocks(L):
    heads = {0} | {q for x in L if x[0] == 'bctr' for q in x[1] if q < len(L)} | {x[2] for x in L if x[2] is not None and 0 <= x[2] < len(L)}
    for i, x in enumerate(L):
        if (x[2] is not None or x[0] in ('blr', 'bctr')) and i + 1 < len(L): heads.add(i + 1)
    h = sorted(heads); return [(a, b) for a, b in zip(h, h[1:] + [len(L)])]

def run(L, a, b):
    env = {}; eff = []; written = {}; reads = set()
    def rd(r):
        if r in env: return env[r]
        reads.add(r); return ('sp', 0) if r == 'r1' else ('in', r)
    def wr(r, v): env[r] = v; written[r] = v
    def add(x, n):
        if n == 0: return x
        if n == '?' or x[0] == '+k' and x[2] == '?': return ('+k', x if x[0] != '+k' else x[1], '?')
        if x[0] == 'sp': return ('sp', x[1] + n)
        if x[0] == '+k': return add(x[1], x[2] + n)
        if x[0] == 'k': return ('k', x[1] + n)
        return ('+k', x, n)
    def plus(x, y):
        if y[0] == 'k': return add(x, y[1])
        if x[0] == 'k': return add(y, x[1])
        return ('+',) + tuple(sorted((x, y), key=repr))
    def k(s):
        if s == '?': return s
        try: return int(s, 0)
        except ValueError: return None
    args = {}
    for i in range(a, b):
        op, o, t, note, s = L[i]
        if op == 'nop' or re.search(r'\(r1\)$', s) and re.match(r'(std|ld|stfd|lfd) (r0|r2|r1[4-9]|r2\d|r3[01]|f1[4-9]|f2\d|f3[01]),', s): continue
        if op in ('mflr', 'mtlr', 'stdu') or s.startswith('addi r1,r1,') or op == 'ld' and s.startswith('ld r2,'): continue
        m = re.match(r'(-?\w+|\?)\((r\d+)\)$', o[-1]) if o and op != 'bctr' else None
        if note and op in ('bl',):
            eff.append(('call', note, tuple(sorted((r, v) for r, v in args.items()))))
        elif op == 'bctrl':
            eff.append(('call*', rd('ctr'), tuple(sorted((r, v) for r, v in args.items()))))
        if op in ('bl', 'bctrl'):
            n = sum(e[0][:4] == 'call' for e in eff)
            for r in ['r%d' % q for q in range(3, 13)] + ['f%d' % q for q in range(14)] + ['r0']: env.pop(r, None); written.pop(r, None)
            for r in ('r3', 'f1'): env[r] = ('ret', n, r[0])
            args = {}; continue
        if note and op == 'b': eff.append(('call', note, ())); continue
        if op == 'b': continue
        if op == 'blr': continue
        if op in ('bctr',): eff.append(('jump', rd('ctr'))); continue
        if op.startswith('b') and (t is not None or op.endswith('lr')):
            base = op[:-2] if op.endswith('lr') and op != 'blr' else op
            if base in ('bdnz', 'bdz'): eff.append(('loop',)); continue
            c = o[0] if o and o[0].startswith('cr') else 'cr0'
            eff.append(('if', {'bne':'beq','bge':'blt','ble':'bgt','bns':'bso','bnu':'bun','bdz':'bdnz'}.get(base, base), rd(c))); continue
        if note is not None: v = ('T', note); wr(o[0], v); args[o[0]] = v; continue
        if op.startswith('cmp') or op.startswith('fcmp'):
            if not o[0].startswith('cr'): o = ['cr0'] + o
            y = ('k', k(o[2])) if k(o[2]) is not None else rd(o[2]); wr(o[0], (op.replace('cmplwi', 'cmplw').replace('cmpwi', 'cmpw').replace('cmpldi', 'cmpld').replace('cmpdi', 'cmpd'), rd(o[1]), y)); continue
        if op.startswith('st') or op in ('dcbz', 'icbi', 'dcbst'):
            if m: ad = add(rd(m[2]), k(m[1])); src = rd(o[0])
            else:
                x, y = o[-2], o[-1]; ad = rd(y) if x in ('r0', '0') else plus(rd(x), rd(y)); src = rd(o[0]) if len(o) == 3 else ('k', 0)
            if op.rstrip('x').endswith('u') and op not in ('stu',): wr(m[2] if m else o[1], ad)
            eff.append(('st', re.sub(r'u?x?$', '', op), ad, src)); continue
        if re.match(r'l([bhwd]|f[sd]|v)[a-z]*$', op) and (m or len(o) == 3) and op not in ('li', 'lis'):
            if m: ad = add(rd(m[2]), k(m[1]))
            else: ad = rd(o[2]) if o[1] in ('r0', '0') else plus(rd(o[1]), rd(o[2]))
            if re.search(r'ux?$', op): wr(m[2] if m else o[1], ad)
            v = ('ld', re.sub(r'u?x?$', '', op), ad)
        elif op == 'mr' or op == 'fmr': v = rd(o[1])
        elif op == 'clrldi' and o[2] == '32': v = rd(o[1])
        elif op == 'li': v = ('k', k(o[1]))
        elif op == 'lis': v = ('k', k(o[1]) << 16)
        elif op in ('addi',): v = add(rd(o[1]), k(o[2]))
        elif op == 'add': v = plus(rd(o[1]), rd(o[2]))
        elif op == 'mtctr': wr('ctr', rd(o[0])); continue
        elif op == 'extsw': v = rd(o[1])
        else:
            if not o or not REG.match(o[0]): eff.append(('op', op)); continue
            q = [('k', k(x)) if k(x) is not None else rd(x) if REG.match(x) else ('s', x) for x in o[1:]]
            rc = op.endswith('.'); op = op.rstrip('.')
            if op in ('mullw', 'and', 'or', 'xor', 'fadds', 'fmuls', 'fadd', 'fmul', 'mulld', 'nor'): q.sort(key=repr)
            if op in ('fmadds', 'fmsubs', 'fnmsubs', 'fmadd'): q[:2] = sorted(q[:2], key=repr)
            v = (op,) + tuple(q)
            if rc: wr('cr0', ('cmpw', v, ('k', 0)))
        wr(o[0], v)
        if re.match(r'(r([3-9]|10)|f([1-9]|1[0-3]))$', o[0]): args[o[0]] = v
    return eff, written, reads

def liveness(L, B, R):
    at = {a: n for n, (a, b) in enumerate(B)}; succ = []
    for a, b in B:
        op, o, t, note, s = L[b - 1]; u = []
        if op == 'bctr': u += [at[q] for q in set(o) if q in at]
        if t in at: u.append(at[t])
        if not (op in ('b', 'blr', 'bctr')) and b in at: u.append(at[b])
        succ.append(u)
    live = [set() for _ in B]; ch = True
    while ch:
        ch = False
        for n in range(len(B) - 1, -1, -1):
            out = set().union(*[live[s] for s in succ[n]]) if succ[n] else set()
            new = R[n][2] | (out - set(R[n][1]))
            if new != live[n]: live[n] = new; ch = True
    return [set().union(*[live[s] for s in u]) if u else set() for u in succ], succ

class Fail(Exception): pass
def uni(x, y, M, N):
    if not isinstance(x, tuple) or not isinstance(y, tuple):
        if x != y and '?' not in (x, y): raise Fail
        return
    if x[:1] == ('in',) and y[:1] == ('in',) or x[:1] == ('sp',) and y[:1] == ('sp',):
        if x[1][0:1] != y[1][0:1] if x[0] == 'in' else False: raise Fail
        if M.setdefault(x, y) != y or N.setdefault(y, x) != x: raise Fail
        return
    if type(x) != type(y): raise Fail
    if isinstance(x, tuple):
        if x[:1] == ('T',) == y[:1]:
            if '?' in (x[1], y[1]) or x[1] == y[1]: return
            raise Fail
        if x[:1] == ('call',) == y[:1]:
            if x[1] != y[1] and y[1].startswith('fn_') and x[1].startswith('fn_'): raise Fail
            x, y = x[2], y[2]; d, e = dict(x), dict(y)
            both = d.keys() & e.keys()
            for r in sorted(both):
                if r[0] == 'r' and int(r[1:]) > 8 and 'r8' not in both: continue
                uni(d[r], e[r], M, N)
            return
        if len(x) != len(y): raise Fail
        if x and x[0] == '+':
            for p in ((1, 2), (2, 1)):
                m, n = dict(M), dict(N)
                try: uni(x[1], y[p[0]], m, n); uni(x[2], y[p[1]], m, n)
                except Fail: continue
                M.update(m); N.update(n); return
            raise Fail
        for p, q in zip(x, y): uni(p, q, M, N)
    elif x != y: raise Fail

def pair(E, G, M, N):
    """unmatched effects on both sides after greedy pairing"""
    left = []; G = list(G)
    for e in E:
        best = None
        for j, g in enumerate(G):
            m, n = dict(M), dict(N)
            try: uni(e, g, m, n)
            except Fail: continue
            c = (len(m) - len(M), j)
            if best is None or c < best[0]: best = (c, j, m, n)
            if c[0] == 0: break
        if best is None: left.append(e)
        else: M.clear(); M.update(best[2]); N.clear(); N.update(best[3]); G.pop(best[1])
    return left, G

def show(x):
    if not isinstance(x, tuple): return str(x)
    if not x: return ''
    h = x[0]
    if h == 'in': return x[1]
    if h == 'k': return str(x[1])
    if h == 'sp': return 'sp%d' % x[1]
    if h == 'T': return '@' + x[1]
    if h == 'ret': return 'ret%d' % x[1]
    if h == '+k': return '%s+%s' % (show(x[1]), x[2])
    if h == '+': return '(%s+%s)' % (show(x[1]), show(x[2]))
    if h == 'ld': return '%s[%s]' % (x[1], show(x[2]))
    if h == 'st': return '%s[%s]=%s' % (x[1], show(x[2]), show(x[3]))
    if h == 'out': return 'out ' + show(x[1])
    if h in ('call', 'call*'): return 'call %s(%s)' % (show(x[1]), ', '.join('%s=%s' % (r, show(v)) for r, v in x[2]))
    return '%s(%s)' % (h, ', '.join(show(y) for y in x[1:]))

def analyse(L):
    B = blocks(L); R = [run(L, a, b) for a, b in B]; out, succ = liveness(L, B, R); E = []
    for n, (e, w, r) in enumerate(R):
        E.append(e + [('out', v) for q, v in sorted(w.items()) if q in out[n] and not (v == ('in', q)) and v[0] != 'ret'])
    return B, E, succ
def shape(e): return tuple(sorted(x[0] + (x[1] if x[0] in ('st', 'call') and isinstance(x[1], str) else '') for x in e if x[0] != 'out'))

def compare(a, obj):
    """(blocks same, blocks original, blocks ours, [(kind, index, index, left, right)])"""
    X, Y = original(a), ours(a, obj); BX, EX, _ = analyse(X); BY, EY, _ = analyse(Y)
    sx, sy = [shape(e) for e in EX], [shape(e) for e in EY]; same = 0; D = []; SM, SN = {}, {}
    for op, i1, i2, j1, j2 in SequenceMatcher(None, sx, sy, autojunk=False).get_opcodes():
        for q in range(max(i2 - i1, j2 - j1)):
            i, j = i1 + q if i1 + q < i2 else None, j1 + q if j1 + q < j2 else None
            if i is None or j is None:
                e = EX[i] if j is None else EY[j]
                if e: D.append(('only original' if j is None else 'only ours', i, j, e if j is None else [], e if i is None else []))
                continue
            M, N = dict(SM), dict(SN)
            l, r = pair(EX[i], EY[j], M, N)
            for u, v in M.items():
                if u[0] == 'sp': SM[u] = v; SN[v] = u
            if any(x[0] != 'out' for x in l + r): D.append(('differs', i, j, l, r))
            elif l or r: D.append(('flow', i, j, l, r)); same += 1
            else: same += 1
    return same, BX, BY, D

if __name__ == '__main__':
    A = [x for x in sys.argv[1:] if x != '-v']; a = int(A[0], 16); obj = A[1] if len(A) > 1 else 'build/doctor/%08x.o' % a
    same, BX, BY, D = compare(a, obj)
    print('%08x  %d of %d blocks do the same (ours has %d)' % (a, same, len(BX), len(BY)))
    if '-v' in sys.argv:
        for kind, i, j, l, r in D:
            print('%s  [%s | %s]' % (kind, '-'.join(map(str, BX[i])) if i is not None else '', '-'.join(map(str, BY[j])) if j is not None else ''))
            for x in l: print('   - ' + show(x)[:170])
            for x in r: print('   + ' + show(x)[:170])
