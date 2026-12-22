"""Does unused context flip a tie? ctx.py TEMPLATE.cpp [flags]: the template's best
variants (three texts of the lowest score), each behind unused declarations and
inline functions of several kinds and counts. GCC 4.1 breaks some register and
operand-order ties by declaration ids, which anything declared earlier shifts.
Writes TEMPLATE_ctx.cpp when one matches."""
import re, sys
from pathlib import Path
A = sys.argv[1:]; sys.argv = sys.argv[:1]
sys.path[:0] = ['tools', 'tools/research']
import tpl
from check import compile_texts
from common import Object
KIND = {
    'v': lambda i: f'extern int cx_v{i};\n',
    'f': lambda i: f'int cx_f{i}(int, int);\n',
    's': lambda i: f'struct cx_s{i} {{ int a, b; }};\n',
    'i': lambda i: f'static inline int cx_i{i}(int a, int b) {{ return a - b; }}\n',
    'c': lambda i: f'static inline int cx_c{i}(int** a, int** b) {{ return *a ? *b - *a : 0; }}\n',
    'l': lambda i: f'static inline int cx_l{i}(int n) {{ int r = 0; for (int i = 0; i < n; ++i) r += i; return r; }}\n',
}
for p in [x for x in A if x.endswith('.cpp')]:
    src = Path(p).read_text()
    fl = [x for x in A if x[0] == '-'] or (re.search(r'^// flags: (.*)$', src, re.M) or [0, tpl.HK])[1].split()
    mem = [int(x, 16) for l in re.findall(r'^// for: (.*)$', src, re.M) for x in l.split()]
    vs = tpl.expand(re.sub(r'^// for: .*\n', '', src, flags=re.M)); a = mem[0]
    def run(vs):
        tx = {i: tpl.subst(v.replace('//BODY\n', ''), a) for i, v in enumerate(vs)}
        return sorted((2 if isinstance(r, str) else tpl.score(Object(r), a, tpl.aliases(tx[i]))[2], i) for i, r in compile_texts(tx, fl).items())
    r = run(vs[:4000]); seen = [vs[i] for s, i in r if s <= r[0][0] + .002][:3]
    if r[0][0] == 0 or r[0][0] > .3: print(p, 'skipped, best', r[0][0]); continue
    cand = []
    for v in seen:
        for k, f in KIND.items():
            for n in (1, 2, 3, 5, 8, 13, 21, 34):
                cand.append((v.replace('//BODY\n', ''.join(map(f, range(n))) + '//BODY\n'), k, n))
    q = run([c[0] for c in cand])
    print('%s %.3f -> %.3f by %s%d' % (p, r[0][0], q[0][0], *cand[q[0][1]][1:]), '%d of %d match' % (sum(s == 0 for s, _ in q), len(q)), flush=True)
    if q[0][0] == 0: Path(p[:-4] + '_ctx.cpp').write_text('// for: ' + ' '.join('%x' % m for m in mem) + '\n' + cand[q[0][1]][0])
