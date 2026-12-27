"""What is still wrong with a large draft once registers are set aside?
  python tools/research/regsolve/ra.py ADDR SOURCE.cpp [-v]
Uses the compiler with controls (not in this repository, see README.md) if its
container runs or it is in build/instr/ppu-gcc (Linux), else tools/ppu-gcc:
same score, but no forced registers. The method is
boktai3-decomp's (github.com/moozilla/boktai3-decomp, MIT): line both listings
up at their calls, count what differs with and without registers, then ask the
compiler for the original's registers (WKC_FORCE) and count again."""
import sys; sys.path[:0] = ['tools/research/doctor', 'tools', 'tools/research']
import io, os, re, subprocess, tarfile
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path
import logic as L, permute as P
BOX = 'wkc2-instr'; HERE = Path('build/instr/ppu-gcc')
Path('build/instr').mkdir(parents=True, exist_ok=True)
REG = re.compile(r'(?<![\w.])(?:cr[0-7]|[rfv]\d+)\b')
JOBS = int(os.environ.get('WKC2_JOBS', 14))

def boxed():
    """is the compiler with controls there?"""
    global _box
    if _box is None:
        try: _box = subprocess.run(['docker', 'exec', BOX, 'true'], capture_output=True).returncode == 0
        except OSError: _box = False
        if not _box and not HERE.exists(): print('(ordinary compiler: no forced registers)', file=sys.stderr)
    return _box
_box = None

def run(jobs, dumps=False):
    """[(source, flags, {knob: value})] -> [{'o': object, 's': assembly, 'd': knob dump, 'l': .lreg, 'e': errors}]"""
    if not boxed(): return run_here(jobs, dumps)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w') as tf:
        def add(n, b):
            i = tarfile.TarInfo(n); i.size = len(b); tf.addfile(i, io.BytesIO(b))
        tf.add('include', arcname='include')
        for n, (t, fl, env) in enumerate(jobs):
            add(f'{n}/x.cpp', t.encode())
            e = ''.join(f"export {k}='{v}'\n" for k, v in env.items())
            add(f'{n}/go', (f"{e}G=/opt/ppu/bin/ppu-lv2-g++\n"
                            f"{'WKC_DUMP=d ' if dumps else ''}$G {' '.join(fl)} -I../include {'-dl ' if dumps else ''}-dp -S x.cpp -o s 2>e && $G -c -x assembler s -o o 2>>e && /opt/ppu/bin/ppu-lv2-objdump -dr o > t\n"
                            + ("mv x.cpp.*lreg l 2>/dev/null\n" if dumps else '')).encode())
    w = f'/tmp/ra{os.getpid()}'
    sh = f'rm -rf {w}; mkdir {w}; cd {w}; tar xf -; ls | grep -v include | xargs -P {JOBS} -I@ sh -c "cd @; sh ./go"; tar cf - --exclude=include --exclude=x.cpp --exclude=go .; rm -rf {w}'
    r = subprocess.run(['docker', 'exec', '-i', BOX, 'sh', '-c', sh], input=buf.getvalue(), capture_output=True)
    out = [{} for _ in jobs]
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as tf:
        for m in tf.getmembers():
            if m.isfile():
                _, n, f = m.name.split('/'); b = tf.extractfile(m).read(); out[int(n)][f] = b if f == 'o' else b.decode(errors='replace')
    return out

def run_here(jobs, dumps):
    """run() without Docker, on Linux: the knobs work if HERE exists, else they are ignored"""
    import tempfile
    from concurrent.futures import ThreadPoolExecutor
    B = ((HERE if HERE.exists() else Path('tools/ppu-gcc')) / 'bin').resolve(); I = Path('include').resolve()
    def one(j):
        t, fl, knobs = j; r = {}; E = {**os.environ, **knobs, **({'WKC_DUMP': 'd'} if dumps else {})}
        with tempfile.TemporaryDirectory() as w:
            w = Path(w); (w / 'x.cpp').write_text(t, encoding='utf8')
            go = lambda *a: subprocess.run([str(B / a[0]), *a[1:]], cwd=w, capture_output=True, text=True, env=E)
            c = go('ppu-lv2-g++', *fl, f'-I{I}', *(['-dl'] if dumps else []), '-dp', '-S', 'x.cpp', '-o', 's'); r['e'] = c.stderr
            if c.returncode == 0 and go('ppu-lv2-g++', '-c', '-x', 'assembler', 's', '-o', 'o').returncode == 0:
                r.update(o=(w / 'o').read_bytes(), s=(w / 's').read_text(errors='replace'), t=go('ppu-lv2-objdump', '-dr', 'o').stdout, d=(w / 'd').read_text() if (w / 'd').exists() else '')
                r['l'] = ''.join(p.read_text(errors='replace') for p in w.glob('x.cpp.*lreg'))
        return r
    with ThreadPoolExecutor(JOBS) as ex: return list(ex.map(one, jobs))

def key(x):
    """an instruction without registers and stack offsets"""
    op, ops, t, note, s = x
    if op == 'nop': return 'nop'
    if op == 'bl' or (note or '').startswith('tail'): return f'{op} {(note or "").replace("__dynamic_cast", "fn_00bc3e60")}'
    a = []
    for o in ops if t is None or op != 'bctr' else []:
        if re.search(r'\(r1\)$', str(o)): o = 'S(r1)'
        if str(o).endswith('(r2)'): o, note = 'T(r2)', None
        a.append(REG.sub('R', str(o)))
    if ops and op in ('addi',) and len(ops) > 1 and ops[1] == 'r1': a[-1] = 'S'
    if t is not None: a = a[:-1]
    return f'{op} {",".join(a)}' + (f' {note}' if note else '')
def keys(X):
    """key() of each; the word behind a call is the linker's (nop or the TOC restore)"""
    k = [key(x) for x in X]
    for i in range(1, len(X)):
        if X[i - 1][0] == 'bl' and (X[i][0] == 'nop' or X[i][4] == 'ld r2,40(r1)'): k[i] = 'restore'
    return k
def full(x):
    """what makes a register or stack difference visible (addresses are the linker's)"""
    if x[0] == 'nop' or x[4] == 'ld r2,40(r1)': return ()
    if x[0] == 'bl' or (x[3] or '').startswith('tail'): return (x[0],)
    if x[2] is not None: return (x[0], tuple(map(str, x[1][:-1])))
    return (x[0], tuple(re.sub(r'.*\(r2\)$', '(r2)', str(o)) for o in x[1]))

def align(X, Y):
    """[(i or None, j or None)]: calls that both sides make pair up first, then the code between them"""
    kx, ky = keys(X), keys(Y)
    cx = [i for i, x in enumerate(X) if x[0] in ('bl', 'bctrl')]; cy = [j for j, y in enumerate(Y) if y[0] in ('bl', 'bctrl')]
    pin = [(cx[a + k], cy[b + k]) for a, b, n in SequenceMatcher(None, [kx[i] for i in cx], [ky[j] for j in cy], autojunk=False).get_matching_blocks() for k in range(n)]
    out, i0, j0 = [], 0, 0
    for i, j in pin + [(len(X), len(Y))]:
        for op, a, b, c, d in SequenceMatcher(None, kx[i0:i], ky[j0:j], autojunk=False).get_opcodes():
            if op == 'equal': out += [(i0 + a + k, j0 + c + k) for k in range(b - a)]
            else: out += [(i0 + k, None) for k in range(a, b)] + [(None, j0 + k) for k in range(c, d)]
        if i < len(X): out.append((i, j))
        i0, j0 = i + 1, j + 1
    return out

_orig = {}; _objdump = L.objdump
def original(a):
    if a not in _orig:
        L.objdump = _objdump if not boxed() else lambda args: subprocess.run(['docker', 'exec', BOX, '/opt/ppu/bin/ppu-lv2-objdump', *args[:-1], '//tmp/EBOOT.elf'], capture_output=True, text=True).stdout
        _orig[a] = L.original(a)
    return _orig[a]
def ours(a, r):
    p = Path(f'build/instr/o{os.getpid()}.o'); p.write_bytes(r['o']); L.objdump = lambda args: r['t']
    try: return L.ours(a, str(p))
    finally: p.unlink()

def measure(a, r):
    """{shape: instructions one side lacks (registers ignored), moved: in another place, regs: other registers or stack slots, pairs, X, Y}"""
    X, Y = original(a), ours(a, r); A = align(X, Y)
    kx, ky = keys(X), keys(Y); dx, dy = Counter(kx[i] for i, j in A if j is None), Counter(ky[j] for i, j in A if i is None)
    moved = sum((dx & dy).values()); s = max(sum(dx.values()), sum(dy.values())) - moved
    g = sum(i is not None and j is not None and full(X[i]) != full(Y[j]) for i, j in A)
    return dict(shape=s, moved=moved, regs=g, pairs=A, X=X, Y=Y)

def uids(a, s):
    """the insn number behind each word of our function"""
    m = re.search(rf'^\.(?:fn_)?{a:08x}:|^\.fn_{a:08x}:', s, re.M); out = []; u = None
    for l in s[m.end():].split('\n'):
        l = l.strip()
        if l.startswith('.size') and f'fn_{a:08x}' in l: break
        if not l or l[0] in '.#' or re.match(r'\S+:$', l):
            if l.startswith('.long'): out.append(None)
            continue
        g = re.search(r'#\s+(\d+)\s', l)
        if g: u = int(g[1])
        out.append(u)
    return out

def pseudos(a, l):
    """{insn number: pseudo registers it mentions}"""
    x = re.split(r'(?m)^;; Function ', l); t = next((p for p in x if f'{a:08x}' in p.split('\n', 1)[0] and 'stub' not in p.split('\n', 1)[0]), x[-1])
    D = {}
    for m in re.finditer(r'(?ms)^\((?:insn|call_insn|jump_insn)\S* (\d+)(.*?)(?=^\(|\Z)', t):
        D[int(m[1])] = {int(q) for q in re.findall(r'\(reg\S* (\d+)', m[2]) if int(q) >= 114}
    return D

def places(d):
    """{pseudo: hard register}, from the knob dump"""
    R = {}
    for l in d.split('\n'):
        f = l.split()
        if f[:1] == ['L']:
            for q in f[7:]: R[int(q)] = int(f[6])
        elif f[:1] == ['G']: R[int(f[1])] = int(f[7])
    return R

def number(n): return int(n[1:]) + {'r': 0, 'f': 32, 'v': 77}[n[0]] if n[0] in 'rfv' else 68 + int(n[2:])

def wants(a, r, m):
    """{pseudo: Counter of hard registers the original uses in its place}"""
    U = uids(a, r['s']); Q = pseudos(a, r['l']); H = places(r['d']); V = defaultdict(Counter)
    if len(U) != len(m['Y']): return V, H, f"{len(U)} lines, {len(m['Y'])} words"
    for i, j in m['pairs']:
        if i is None or j is None or U[j] is None: continue
        p, q = REG.findall(m['X'][i][4]), REG.findall(m['Y'][j][4])
        for u, v in zip(p, q):
            for z in Q.get(U[j], ()):
                if H.get(z) == number(v): V[z][number(u)] += 1
    return V, H, ''

def total(m): return m['shape'] + m['moved'] + m['regs']

def force(a, text, flags, rounds=4, env=None):
    """the draft with the original's registers asked for: (best measure, knobs, first measure, note)"""
    env = {'WKC_FN': f'fn_{a:08x}', **(env or {})}; F = {}; best = first = None; note = ''
    for n in range(rounds):
        e = dict(env)
        if F: e['WKC_FORCE'] = ','.join(f'{k}:{v}' for k, v in F.items())
        r = run([(text, flags, e)], True)[0]
        if 'o' not in r: note = r.get('e', '')[:300]; break
        m = measure(a, r); m['env'] = e; first = first or m
        if best is None or total(m) < total(best): best = m
        if not total(m): break
        V, H, note = wants(a, r, m); G = {k: c.most_common(1)[0][0] for k, c in V.items()}
        if not G or {**F, **G} == F: break
        F.update(G)
        if len(F) > 250: F = {k: v for k, v in F.items() if v != H.get(k)}
    return best, first, note

if __name__ == '__main__':
    a = int(sys.argv[1], 16); b, f, note = force(a, Path(sys.argv[2]).read_text(encoding='utf8'), P.flags_at(a))
    if not f: sys.exit(note)
    for n, m in (('as written', f), ("with the original's registers", b)): print(f"{a:08x} {n}: {m['shape']} wrong, {m['moved']} moved, {m['regs']} registers, {len(m['Y'])} of {len(m['X'])} instructions")
    if note: print(note)
    if '-v' in sys.argv:
        last = None
        for i, j in b['pairs']:
            x, y = b['X'][i] if i is not None else None, b['Y'][j] if j is not None else None
            if x and y and full(x) == full(y): continue
            print(f"{'' if i is None else hex(4 * i)[2:]:>5} {x[4] + ' ' + (x[3] or '') if x else '':42} | {y[4] + ' ' + (y[3] or '') if y else ''}")
