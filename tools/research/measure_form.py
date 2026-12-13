# measure_form.py FORMFILE FUNC ADDRFILE OUTDIR [reorders]: apply FUNC(code)->[(extra decls, code)] (or FUNC(decls, code))
import sys, re, struct, multiprocessing, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # tools/
from pathlib import Path
import lift, permute
from lift import arity_finder, file_text
from check import compile_all, compare, reloc_masks
from common import Object, Original, load_functions
import lift as _l; ns = dict(permute.__dict__); ns["lift"] = _l; exec(open(sys.argv[1]).read(), ns); FORM = ns[sys.argv[2]]
REORD = int(os.environ.get('REORD', '0'))
W = {}
def init():
    W['o'] = Original(); W['F'] = load_functions(); W['ar'] = arity_finder(W['o'], W['F'])
def one(a):
    F = W['F']
    try:
        r = lift.lift(a, struct.unpack(f'>{F[a]//4}I', W['o'].read(a, F[a])), W['ar'])
    except Exception:
        return a, []
    if not r: return a, []
    d, c, calls = r
    out = []
    if os.environ.get('CALLEES'):
        out = []
        for nc, ncalls in FORM(c, calls):
            for x in [nc] + (permute.flips(nc)[:4] if os.environ.get('FLIPS') else []):
                out.append(file_text([], ncalls, [(a, d, x)]))
        return a, out
    try:
        res = FORM(c)
    except TypeError:
        res = [(nd, nc) for nd, nc in FORM(d, c)]
        if os.environ.get('FULLDECLS'):
            out = [file_text([], calls, [(a, nd, x)]) for nd, nc in res for x in [nc] + (permute.reorders(nc)[:REORD] if REORD else []) + (permute.flips(nc)[:4] + permute.tail_flips(nc)[:2] if os.environ.get('FLIPS') else [])]
            return a, out
        res = [([x for x in nd if x not in d], nc) for nd, nc in res]
    res = [([], x) if isinstance(x, str) else x for x in res]
    for extra, v in res:
        for x in [v] + (permute.reorders(v)[:REORD] if REORD else []) + (permute.flips(v)[:4] + permute.tail_flips(v)[:2] if os.environ.get('FLIPS') else []):
            out.append(file_text([], calls, [(a, d + extra, x)]))
    return a, out
if __name__ == '__main__':
    out = Path(sys.argv[4]).resolve(); out.mkdir(parents=True, exist_ok=True)
    todo = [int(x, 16) for x in open(sys.argv[3]).read().split()]
    paths = {}
    with multiprocessing.Pool(int(os.environ.get('J', '2')), initializer=init) as pool:
        for a, texts in pool.imap(one, todo, chunksize=4):
            for k, t in enumerate(texts):
                p = out / f'f_{a:08x}_{k}.cpp'; p.write_text(t); paths[p] = a
    print(len(todo), 'functions,', len(paths), 'variants')
    res = compile_all(list(paths)); o = Original(); F = load_functions(); best = {}
    for p, data in res.items():
        if isinstance(data, str): continue
        a = paths[p]; ob = Object(data)
        for name, sec, st, sz in ob.functions():
            if name == f'.fn_{a:08x}':
                fz, _ = compare(ob.section_bytes(sec)[st:st+sz], o.read(a, F[a]), reloc_masks(ob, sec, st, sz))
                if fz > best.get(a, (-1,))[0]: best[a] = (fz, p.name)
    hit = sorted(a for a, (f, _) in best.items() if f == 100.0)
    (out / 'hits.txt').write_text(''.join(f'{a:08x} {best[a][1]}\n' for a in hit))
    print(len(best), 'compiled,', len(hit), 'match:', ' '.join(f'{a:08x}' for a in hit))
