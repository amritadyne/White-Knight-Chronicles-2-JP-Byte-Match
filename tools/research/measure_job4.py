# Lift the failures of one reason with this tools/ copy, compile them with
# compile_all (safe beside a pipeline) and count matches.
import sys, re, struct, multiprocessing, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tools'))
from collections import Counter
from pathlib import Path
import lift
from lift import arity_finder, file_text
from check import compile_all, compare, reloc_masks
from common import Object, Original, load_functions
W = {}
def init():
    W['o'] = Original(); W['F'] = load_functions(); W['ar'] = arity_finder(W['o'], W['F'])
def one(a):
    F = W['F']; lift.WHY = Counter()
    try:
        r = lift.lift(a, struct.unpack(f'>{F[a]//4}I', W['o'].read(a, F[a])), W['ar'])
    except Exception as e:
        return a, None, 'exc ' + repr(e)[:60]
    if not r: return a, None, next(iter(lift.WHY), 'none')
    d, c, calls = r
    return a, file_text([], calls, [(a, d, c)]), 'ok'
if __name__ == '__main__':
    pat, out = sys.argv[1], Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    todo = [int(l[:8], 16) for l in open(os.environ.get('FAILS', 'build/fails.txt')) if re.search(pat, l)]
    paths = {}; why = Counter()
    with multiprocessing.Pool(int(os.environ.get('J', '2')), initializer=init) as pool:
        for a, t, w in pool.imap(one, todo, chunksize=8):
            why[w] += 1
            if t:
                p = out / f'f_{a:08x}.cpp'; p.write_text(t); paths[p] = a
    print(len(todo), 'functions;', why.most_common(8))
    res = compile_all(list(paths)); o = Original(); F = load_functions(); hit = []; pct = []
    for p, data in res.items():
        if isinstance(data, str): continue
        a = paths[p]; ob = Object(data)
        for name, sec, st, sz in ob.functions():
            if name == f'.fn_{a:08x}':
                fz, _ = compare(ob.section_bytes(sec)[st:st+sz], o.read(a, F[a]), reloc_masks(ob, sec, st, sz))
                pct.append((fz, a))
                if fz == 100.0: hit.append(a)
    pct.sort(reverse=True)
    (out / 'pct.txt').write_text(''.join(f'{a:08x} {p:.1f}\n' for p, a in pct))
    print(len(paths), 'lifted,', len(hit), 'match,', sum(1 for p, _ in pct if p >= 90), 'at 90%+')
    print(' '.join(f'{a:08x}:{p:.0f}' for p, a in pct[:40]))
