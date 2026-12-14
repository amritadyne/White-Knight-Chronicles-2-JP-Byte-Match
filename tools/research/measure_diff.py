# measure_diff.py NEWLIFT LIST OUTDIR: lift each address in LIST with the repo's
# tools/lift.py (or OLDLIFT=path) and with NEWLIFT (a modified copy of lift.py);
# compile the ones whose text changed, old and new text, one function per file
# (build/OUTDIR/o_*.cpp, f_*.cpp; compile_all, so safe beside a pipeline), and
# compare. LIST lines: `address [MATCH]`, MATCH marking functions that match now.
# Prints gains and losses against the old text compiled alone; pct.txt has
# `address new% old% size [was]`. J=4 sets the worker count.
import sys, re, struct, multiprocessing, os, importlib.util
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO + '/tools')
from collections import Counter
from pathlib import Path
from check import compile_all, compare, reloc_masks
from common import Object, Original, load_functions
if os.environ.get('OLDLIFT'):
    _so = importlib.util.spec_from_file_location('lift_old', os.environ['OLDLIFT']); old = importlib.util.module_from_spec(_so)
    sys.modules['lift_old'] = old; _so.loader.exec_module(old)
else:
    import lift as old
spec = importlib.util.spec_from_file_location('lift_new', sys.argv[1]); new = importlib.util.module_from_spec(spec)
sys.modules['lift_new'] = new; spec.loader.exec_module(new)
W = {}
def init():
    W['o'] = Original(); W['F'] = load_functions(); W['ar'] = old.arity_finder(W['o'], W['F']); W['arn'] = new.arity_finder(W['o'], W['F'])
def run(mod, a):
    F = W['F']; mod.WHY = Counter()
    try:
        r = mod.lift(a, struct.unpack(f'>{F[a]//4}I', W['o'].read(a, F[a])), W['ar' if mod is old else 'arn'])
    except Exception as e:
        if mod is new: print('exc', hex(a), repr(e)[:80], file=sys.stderr)
        return None
    if not r: return None
    d, c, calls = r
    return mod.file_text([], calls, [(a, d, c)])
def one(a):
    t1 = run(old, a); t2 = run(new, a)
    return a, t1, t2
if __name__ == '__main__':
    lst = [l.split() for l in open(sys.argv[2]) if l.strip()]
    todo = [int(x[0], 16) for x in lst]; was = {int(x[0], 16) for x in lst if len(x) > 1 and x[1] == 'MATCH'}
    out = Path(REPO) / 'build' / sys.argv[3]; out.mkdir(parents=True, exist_ok=True)
    paths = {}; st = Counter(); unl = set()
    with multiprocessing.Pool(int(os.environ.get('J', '4')), initializer=init) as pool:
        for a, t1, t2 in pool.imap(one, todo, chunksize=8):
            if t1 == t2: st['same'] += 1; continue
            st['newly lifted' if t1 is None else 'unlifted' if t2 is None else 'changed'] += 1
            if t2 is None: unl.add(a)
            if t2:
                p = out / f'f_{a:08x}.cpp'; p.write_text(t2); paths[p] = a
            if t1 and t2:
                p = out / f'o_{a:08x}.cpp'; p.write_text(t1); paths[p] = a
    print(dict(st), flush=True)
    res = compile_all(list(paths), remember=False); o = Original(); F = load_functions(); hit = []; pct = []; oldp = {}
    for p, data in res.items():
        a = paths[p]
        if p.name.startswith('o_'):
            if isinstance(data, str) or not Path(data).exists(): continue
            ob = Object(data)
            for name, sec, st_, sz in ob.functions():
                if name == f'.fn_{a:08x}':
                    oldp[a] = compare(ob.section_bytes(sec)[st_:st_+sz], o.read(a, F[a]), reloc_masks(ob, sec, st_, sz))[0]
            continue
        if isinstance(data, str) or not Path(data).exists(): pct.append((-1, a)); continue
        ob = Object(data)
        for name, sec, st_, sz in ob.functions():
            if name == f'.fn_{a:08x}':
                fz, _ = compare(ob.section_bytes(sec)[st_:st_+sz], o.read(a, F[a]), reloc_masks(ob, sec, st_, sz))
                pct.append((fz, a))
    pct.sort(reverse=True)
    d = [(p - oldp[a], a) for p, a in pct if a in oldp and p >= 0]
    print('vs old text alone: up', sum(1 for x, _ in d if x > 0.5), 'down', sum(1 for x, _ in d if x < -0.5),
          'sum of changes %.0f' % sum(x for x, _ in d), '; old text matched alone:', sum(1 for a in oldp if oldp[a] == 100.0),
          'new:', sum(1 for p, a in pct if p == 100.0 and a in oldp))
    (out / 'pct.txt').write_text(''.join(f'{a:08x} {p:.1f} {oldp.get(a, -2):.1f} {F[a]}{" was" if a in was else ""}\n' for p, a in pct))
    m = [a for p, a in pct if p == 100.0]
    lost = [a for p, a in pct if p != 100.0 and a in was] + [a for a in unl if a in was]
    gained = [a for a in m if a not in was]
    print(len(pct), 'compiled;', len(gained), 'new matches,', sum(F[a] for a in gained), 'bytes;', len(lost), 'lost (changed text, no longer matching)')
    print('gained', ' '.join(f'{a:08x}' for a in gained[:60]))
    print('lost', ' '.join(f'{a:08x}' for a in lost[:60]))
