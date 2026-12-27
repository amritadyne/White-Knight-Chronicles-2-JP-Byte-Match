"""Port matched sources to the unmatched functions that resemble them (the list
of resemble.py): renames the callees, globals and strings, then hill-climbs over
small edits of the source: a number replaced by the new one or moved by the same
difference, operands swapped, a comparison turned round.
  python tools/research/port_sib.py LIST OUTDIR [SECONDS]
LIST: lines of resemble.py; WKC2_FAR=0.4 edits farther ones too. Solved ones go to OUTDIR/ADDR.cpp (ready for
src/game/); the best of the others to OUTDIR/best_ADDR.txt with its distance."""
import difflib
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, 'tools')
sys.path.insert(0, 'tools/research')
import tpl
from check import compile_texts
from common import Object

FLAGS = {}
for l in open('config/flags.txt'):
    p = l.split(None, 1)
    if len(p) == 2 and p[0].endswith('.cpp'): FLAGS[Path(p[0]).name] = p[1].split()
KEEP = 6
FAR = float(os.environ.get('WKC2_FAR') or 0.12)          # farther than this from the original: needs a human, not small edits


SYM = {}
for p in Path('config').glob('symbols*.txt'):
    for l in open(p):
        q = l.split()
        if len(q) == 2 and re.match(r'[0-9a-f]{8}$', q[0]) and '._Z' in q[1]: SYM.setdefault(q[0], q[1].split(':')[-1])


def named(t, a, b, twins):
    """t with its C++ names renamed for a, and their `// as` lines"""
    out = []
    for h, k in twins:
        m = SYM.get(h)
        if not m: continue
        if b in m: out.append('// as %s %s' % (m.replace(b, a), k)); continue
        q = re.match(r'\._Z(N?K?)(\d+)', m)
        if not q: continue
        n = int(q.group(2)); i = q.end(); old = m[i:i + n]; new = old + '_' + a
        t = re.sub(r'\b%s\b' % old, new, t)
        out.append('// as ' + m[:q.start(2)] + str(len(new)) + new + m[i + n:].replace(str(n) + old, str(len(new)) + new) + ' ' + k)
    return t.rstrip('\n') + '\n' + ''.join(x + '\n' for x in dict.fromkeys(out))


def target(a, k, w):
    d = w & 0x3fffffc
    return a + 4 * k + (d - 0x4000000 if d & 0x2000000 else d)


def tocval(a, w):
    t = tpl.TOCS.get(a) or tpl.TOCS[tpl.TS[min(tpl.bisect.bisect(tpl.TS, a), len(tpl.TS) - 1)]]
    try: return tpl.struct.unpack('>I', tpl.o.read(t + ((w & 0xffff ^ 0x8000) - 0x8000), 4))[0]
    except Exception: return 0


def istoc(w): return w >> 26 == 32 and (w >> 16) & 31 == 2


def cstring(p):
    try: q = tpl.o.read(p, 200).split(b'\0')[0]
    except Exception: return None
    return ''.join(chr(c) if 32 <= c < 127 and c not in b'"\\?' else '\\%03o' % c for c in q)


def compare(a, b):
    """callee, global and string renames; immediates that differ (old, new)"""
    x, y = tpl.words(a), tpl.words(b)
    key = lambda w: (w >> 26, (w & 0x7fe) if w >> 26 in (4, 19, 31, 59, 63) else 0)
    ren, st, imm = {}, {}, []
    for t, i, j, k, l in difflib.SequenceMatcher(None, [key(w) for w in x], [key(w) for w in y], False).get_opcodes():
        if t != 'equal': continue
        for n in range(j - i):
            u, v = x[i + n], y[k + n]
            op = u >> 26
            if op == 18 and u & 3 == v & 3:
                p, q = target(b, k + n, v), target(a, i + n, u)
                if p != q and not b <= p < b + 4 * len(y): ren.setdefault('%08x' % p, '%08x' % q)
            elif istoc(u) and istoc(v):
                p, q = tocval(b, v), tocval(a, u)
                if p != q:
                    ren.setdefault('%08x' % p, '%08x' % q)
                    s, r = cstring(p), cstring(q)
                    if s and r: st.setdefault('"%s"' % s, '"%s"' % r)
            elif op in (7, 8, 10, 11, 12, 13, 14, 15, 24, 25, 28, 29) or op >= 32:
                p, q = v & 0xffff, u & 0xffff
                if op in (58, 62): p &= ~3; q &= ~3
                if p != q: imm.append(((p ^ 0x8000) - 0x8000, (q ^ 0x8000) - 0x8000))
            elif op in (20, 21, 23, 30) and u & 0xffff != v & 0xffff:
                
                for sh in (11, 6, 1): imm.append(((v >> sh) & 31, (u >> sh) & 31))
                imm.append((-(v >> 11) & 31, -(u >> 11) & 31))
                imm += [(1 << p & 0xffff, 1 << q & 0xffff) for p, q in imm[-4:] if p < 16 and q < 16]
    return ren, st, [p for p in dict.fromkeys(imm) if p[0] != p[1]]


def items(t):
    """top-level pieces of a source (inside extern "C" { } too)"""
    out, cur, d, i = [], '', 0, 0
    while i < len(t):
        m = re.match(r'"(?:\\.|[^"\\])*"|//[^\n]*|/\*.*?\*/|#[^\n]*', t[i:], re.S)
        if m and (t[i] != '#' or not cur.strip()):
            s = m.group(0); i += len(s)
            if d == 0 and not cur.strip(): out.append(s + '\n')
            else: cur += s
            continue
        m = re.match(r'extern\s+"C"\s*\{', t[i:]) if not cur.strip() else None
        c = t[i]; cur += c; i += 1
        if c == '{': d += 1
        elif c == '}': d -= 1
        if d == 0 and (c == ';' or c == '}' and re.match(r'\s*(?!;)[\s\S]', t[i:]) and '(' in cur.split('{')[0]):
            out.append(cur); cur = ''
    return out + [cur]


def isolate(t, b):
    """without the other functions a file defines"""
    t = re.sub(r'extern\s+"C"\s*\{(?=[^{}]*\n)', 'extern "C" {', t)
    for m in list(re.finditer(r'\n(?=\w)(?!static|return|if|else|for|while|struct|class)[^\n{};]*\b(?:fn_([0-9a-f]{8})|\w*?([0-9a-f]{8})::~?\w+)\([^;{}]*\)[^;{}]*\{', t))[::-1]:
        h = m.group(1) or m.group(2)
        if h == b or 'stub_' in m.group(0): continue
        i = m.end(); d = 1
        while d and i < len(t): d += {'{': 1, '}': -1}.get(t[i], 0); i += 1
        t = t[:m.start()] + '\n' + t[i:]
    for m in list(re.finditer(r'\n(?:static |extern "C" )?[^\n;{}]*noinline[^\n;{}]*?\b(stub_\w+)\([^\n]*', t))[::-1]:
        if len(re.findall(r'\b%s\b' % m.group(1), t)) == 1: t = t[:m.start()] + t[m.end():]
    return t


NUM = re.compile(r'(?<![\w.#])(0x[0-9a-fA-F]+|0|[1-9]\d*)(?![\w.]|\.\d)')
OPD = r'\w+(?:(?:->|\.)\w+|\[\w+\]|\((?:[^()]|\([^()]*\))*\))*(?:\+\+)?'
BIN = re.compile(r'(?<![\w.>])(%s) (==|!=|<=|>=|<|>|\+|\*|&|\|) (%s)(?![\w(\[]|->|\.\w)' % (OPD, OPD))
FORMS = [(re.compile(r'&(%s)\[([^\[\]]+) - 1\]' % r'[\w.>\-]+\w'), [r'(\1 + \2 - 1)', r'(\2 + \1 - 1)', r'(\1 - 1 + \2)', r'(\1 + (\2 - 1))']),
         (re.compile(r'(?<![\w.>*&])((?:\w+(?:->|\.))*\w+(?:\(\))?)\[([^\[\]]+)\](?=[^=]*[;)])(?! *=[^=])'), [r'(*(\1 + \2))', r'(*(\2 + \1))']),
         (re.compile(r'\((%s) != 0\)' % r'[\w.>\-]+'), [r'(\1)']), (re.compile(r'\bu32 (?=\w+ = |\w+[,)])'), ['int ', 'u64 ']),
         (re.compile(r'\bint (?=\w+ = |\w+[,)])'), ['u32 ', 's64 ']), (re.compile(r'(\w+)\+\+(?=;|\))'), [r'++\1', r'\1 += 1'])]
TURN = {'<': '>', '>': '<', '<=': '>=', '>=': '<='}


def edits(t, imm):
    out = set()
    hd = [m.span() for m in re.finditer(r'^(?://|#)[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"', t, re.M | re.S)]
    free = lambda i: not any(p <= i < q for p, q in hd)
    ds = list(dict.fromkeys(n - o for o, n in imm))[:10]
    ds += [d // k for d in ds[:5] for k in (2, 4, 8, 12, 16) if d % k == 0 and d // k not in ds]
    nums = [m for m in NUM.finditer(t) if free(m.start())]
    byv = {}
    for m in nums: byv.setdefault(m.group(1), []).append(m)
    def put(ms, v):
        s = t
        for m in reversed(ms): s = s[:m.start()] + str(v) + s[m.end():]
        out.add(s)
    for v, ms in byv.items():
        n = int(v, 0)
        new = {q for p, q in imm if p == n} | {q & 0xffff for p, q in imm if p & 0xffff == n}
        new |= {n + d for d in ds if n + d >= 0} | ({n + 1, n - 1} if 0 < n < 33 else set())
        new.discard(n)
        for x in new:
            if x < 0: continue
            if len(ms) > 1: put(ms, x)
            if len(ms) <= 8:
                for m in ms: put([m], x)
    for m in BIN.finditer(t):
        if free(m.start()):
            o = m.group(2)
            out.add(t[:m.start()] + m.group(3) + ' ' + TURN.get(o, o) + ' ' + m.group(1) + t[m.end():])
    for rx, fs in FORMS:
        for m in rx.finditer(t):
            if free(m.start()):
                for f in fs: out.add(t[:m.start()] + m.expand(f) + t[m.end():])
    out.discard(t)
    return out


def swapall(t, imm):
    mp = dict(reversed(imm))
    return NUM.sub(lambda m: str(mp[int(m.group(1), 0)]) if int(m.group(1), 0) in mp else m.group(1), t)


def main():
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    limit = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
    S = {}
    for l in open(sys.argv[1]):
        p = l.split()
        if len(p) < 6: continue
        a, b, f = p[1], p[2], p[5]
        if (out / (a + '.cpp')).exists(): continue
        ren, st, imm = compare(int(a, 16), int(b, 16))
        t = isolate(open(f).read(), b)
        size = int(p[3], 10)
        twin = {h: '%08x' % (int(a, 16) + int(h, 16) - int(b, 16)) for h in re.findall(r'^// as \S+ ([0-9a-f]{8})$', t, re.M) if h != b}
        mp = {**ren, **twin, b: a}
        for q, r in st.items(): t = t.replace(q, r)
        t = re.sub(r'(?<![0-9a-f])[0-9a-f]{8}(?![0-9a-f])', lambda m: mp.get(m.group(0), m.group(0)), t)
        if '// as ' not in t:
            tw = [(b, a)] + [(h, '%08x' % (int(h, 16) + int(a, 16) - int(b, 16))) for h, m in SYM.items() if h != b and b in m]
            t = named(t, a, b, [(h, k) for h, k in tw if int(k, 16) in tpl.fs])
        S[a] = dict(b=b, f=f, imm=imm, seen=set(), beam=[], todo={t, swapall(t, imm)}, ok=None, stale=0, flags=FLAGS.get(Path(f).name, ['-O2']))
    t0 = time.time(); rnd = 0
    while S and time.time() - t0 < limit:
        rnd += 1; texts, flags = {}, {}
        for a, s in S.items():
            for i, t in enumerate(s['todo']):
                if t in s['seen']: continue
                s['seen'].add(t); texts[a, i, t] = t; flags[a, i, t] = s['flags']
        n = {k: '%d' % j for j, k in enumerate(texts)}
        res = compile_texts({n[k]: t for k, t in texts.items()}, {n[k]: v for k, v in flags.items()}) if texts else {}
        got = {}
        for k, t in texts.items():
            r = res[n[k]]
            if isinstance(r, str):
                S[k[0]].setdefault('err', r[:600]); continue
            q = tpl.score(Object(r), int(k[0], 16), tpl.aliases(t))
            got.setdefault(k[0], []).append((0 if q[1] else max(q[2], 1e-6), -q[0], t))
        solved = 0
        for a in list(S):
            s = S[a]; old = s['beam'][0][:2] if s['beam'] else (2, 0)
            s['beam'] = sorted(s['beam'] + got.get(a, []))[:KEEP]
            if not s['beam']:
                (out / ('best_%s.txt' % a)).write_text('from %s %s\n%s' % (s['b'], s['f'], s.get('err'))); del S[a]; continue
            d, z, t = s['beam'][0]
            if d == 0:
                (out / (a + '.cpp')).write_text(t); (out / (a + '.flags')).write_text(' '.join(s['flags'])); solved += 1; del S[a]
                print('SOLVED', a, 'from', s['b'], flush=True); continue
            s['stale'] = 0 if (d, z) < old else s['stale'] + 1
            (out / ('best_%s.txt' % a)).write_text('%.4f %.1f from %s %s\n%s' % (d, -z, s['b'], s['f'], t))
            if s['stale'] > 2 or d > FAR: del S[a]; continue
            s['todo'] = set()
            for _, _, x in s['beam'][:1 if rnd < 3 else 3]: s['todo'] |= edits(x, s['imm'])
        print('round %d: %d versions, %d solved, %d left, %d s' % (rnd, len(texts), solved, len(S), time.time() - t0), flush=True)


if __name__ == '__main__': main()
