# fails.py MATCHFILE OUT [--bytes]: for every unmatched function, lift it and record why it fails (or 'ok'):
# OUT has lines `address size reason`; the census gives count and code bytes per reason.
import sys, struct, multiprocessing, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # tools/
from collections import Counter
import lift
from common import Original, load_functions
W = {}
def init():
    W['o'] = Original(); W['F'] = load_functions(); W['ar'] = lift.arity_finder(W['o'], W['F'])
def one(a):
    F = W['F']; lift.WHY = Counter()
    try:
        r = lift.lift(a, struct.unpack(f'>{F[a]//4}I', W['o'].read(a, F[a])), W['ar'])
    except Exception as e:
        return a, 'exc ' + re.sub(r'\d+','N',repr(e)[:60])
    if r: return a, 'ok'
    return a, next(iter(lift.WHY), 'none')
if __name__ == '__main__':
    matched = {int(x,16) for x in open(sys.argv[1]).read().split()}
    F = load_functions()
    todo = [a for a in sorted(F) if a not in matched and F[a]//4 <= lift.MAX_WORDS]
    with multiprocessing.Pool(int(os.environ.get('J','2')), initializer=init) as pool, open(sys.argv[2],'w') as out:
        c, b = Counter(), Counter()
        for a, w in pool.imap(one, todo, chunksize=16):
            out.write(f'{a:08x} {F[a]} {w}\n'); c[w]+=1; b[w]+=F[a]
    by = b if '--bytes' in sys.argv else c
    print(' count    bytes  reason')
    for w,_ in by.most_common(40): print(f'{c[w]:6d} {b[w]:8d}  {w}')
