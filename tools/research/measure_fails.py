import sys, re, struct, multiprocessing, os
sys.path.insert(0, os.environ.get('TOOLS','build/t2/tools'))
from collections import Counter
import lift
from lift import arity_finder, file_text
from check import compile_texts, compare, reloc_masks
from common import Object, Original, load_functions
W = {}
def init():
    W['o'] = Original(); W['F'] = load_functions(); W['ar'] = arity_finder(W['o'], W['F'])
def one(a):
    F = W['F']; lift.WHY = Counter()
    try:
        r = lift.lift(a, struct.unpack(f'>{F[a]//4}I', W['o'].read(a, F[a])), W['ar'])
    except Exception:
        return a, None, 'exc'
    if not r: return a, None, next(iter(lift.WHY), 'none')
    d, c, calls = r
    return a, file_text([], calls, [(a, d, c)]), 'ok'
if __name__ == '__main__':
    pat = os.environ['PAT']
    todo = [int(l[:8], 16) for l in open('build/try/fails.txt') if re.search(pat, l)]
    texts = {}; why = Counter()
    with multiprocessing.Pool(int(os.environ.get("WKC2_JOBS") or os.cpu_count()), initializer=init) as pool:
        for a, t, w in pool.imap(one, todo, chunksize=8):
            why[w] += 1
            if t: texts[a] = t
    print(len(todo), 'functions;', why.most_common(6))
    res = compile_texts(texts); o = Original(); F = load_functions(); hit = []; pct = []
    for a, data in res.items():
        if isinstance(data, str): continue
        ob = Object(data)
        for name, sec, st, sz in ob.functions():
            if name == f'.fn_{a:08x}':
                fz, _ = compare(ob.section_bytes(sec)[st:st+sz], o.read(a, F[a]), reloc_masks(ob, sec, st, sz))
                pct.append(fz)
                if fz == 100.0: hit.append(a)
    print(len(texts), 'lifted,', len(hit), 'match,', sum(1 for p in pct if p >= 90), 'at 90%+')
