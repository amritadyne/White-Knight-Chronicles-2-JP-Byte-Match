# sib.py CHECK_LOG [DIR]: compare every function our objects emit (also the D0/D1/D2 and C1/C2 copies nobody
# mapped) with every unmatched function. CHECK_LOG is `check.py -v` output; DIR holds more objects to try.
import sys,os,glob,collections
sys.path.insert(0,'tools')
from multiprocessing import Pool
import check
from check import *
M={l[:8] for l in open(sys.argv[1]) if ' MATCH ' in l}
F=load_functions(); O=Original()
T=collections.defaultdict(list)
for a,n in F.items():
    if '%08x'%a not in M and n>=16: T[n].append((a,O.read(a,n)))
def key(b): return bytes(x>>2 for x in b[0::4])  # primary opcodes
K={n:collections.defaultdict(list) for n in T}
for n,v in T.items():
    for a,b in v: K[n][b and b[0]>>2].append((a,b))
def go(ps):
    R=[]
    for p in ps:
        try: ob=Object(p)
        except Exception: continue
        for nm,sec,st,sz in ob.functions():
            c=K.get(sz)
            if not c: continue
            ours=ob.section_bytes(sec)[st:st+sz]; mk=None
            for a,b in c.get(ours[0]>>2,()):
                if sum(x>>2!=y>>2 for x,y in zip(ours[0::4],b[0::4]))>sz//4*0.15+1: continue
                if mk is None: mk=reloc_masks(ob,sec,st,sz)
                f,e=check.compare(ours,b,mk)
                if e: R.append((a,sz,nm,p))
    return R
if __name__=='__main__':
    P=glob.glob('build/obj/**/*.o',recursive=True)+glob.glob(sys.argv[2]+'/*.o' if len(sys.argv)>2 else 'nonexist')
    L=[P[i:i+200] for i in range(0,len(P),200)]
    with Pool(2) as q: R=[x for y in q.imap_unordered(go,L) for x in y]
    R=sorted(set(R))
    D=collections.OrderedDict()
    for a,sz,nm,p in R: D.setdefault(a,[]).append((sz,nm,p))
    print(len(D))
    for a,v in D.items(): print('%08x'%a,v[0][0],len(v),v[0][1][:60],v[0][2][-50:])
