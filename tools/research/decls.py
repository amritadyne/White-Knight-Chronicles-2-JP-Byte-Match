"""Sweeps the number of declarations before a template's code: it decides the
order of some operands (compares, adds), and nothing else.
  python3 tools/research/decls.py build/try/g/NAME.cpp... [-n MAX]
Tries `header_decls<N>`, N 1-MAX (240), on templates without open choices
(climb.py's `.best` files); a match is written to build/try/g/NAME.cpp."""
import re, sys
sys.path[:0] = ['tools', 'tools/research']
from multiprocessing import Pool
from pathlib import Path
import tpl
from check import compile_texts
from climb import JOBS, Tpl, work
HEAD = '''// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<%d>;
'''


def main():
    args = sys.argv[1:]
    top = int(args[args.index('-n') + 1]) if '-n' in args else 240
    T = [Tpl(p) for p in args if p.endswith(('.cpp', '.best'))]
    def src(t, n):
        s = t.text(t.start)
        return s.replace('#include "wkc2.h"\n', '#include "wkc2.h"\n' + HEAD % n, 1)
    texts, flags = {}, {}
    for i, t in enumerate(T):
        for n in range(1, top + 1):
            texts[i, n] = tpl.subst(src(t, n).replace('//BODY\n', ''), t.members[0]); flags[i, n] = t.flags
    res = compile_texts(texts, flags)
    jobs = [(k, v, T[k[0]].members[0], texts[k]) for k, v in res.items() if not isinstance(v, str)]
    best = {}
    with Pool(JOBS) as pool:
        for k, sc in pool.imap_unordered(work, jobs, chunksize=16): best[k[0]] = min(best.get(k[0], ((9,), 0)), (sc, k[1]))
    for i, t in enumerate(T):
        sc, n = best[i]
        print('%s %.3f %.1f%% N=%d' % (Path(t.path).name, sc[0], -sc[1], n))
        if sc[0] == 0:
            Path(t.path.replace('.best', '')).write_text('// for: ' + ' '.join('%08x' % a for a in t.members) + '\n' + src(t, n))


if __name__ == '__main__': main()
