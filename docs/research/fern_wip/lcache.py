import sys,os,struct,pickle; from multiprocessing import Pool
from common import *; import lift as L
o=Original();F=load_functions();AR=L.arity_finder(o,F)
def job(a):
    n=F[a]
    try: return a,L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)),AR)
    except Exception: return a,None
if __name__=='__main__':
    M=set(int(l[:8],16) for l in open('/home/user/land/build/check_base26.log') if ' MATCH' in l)
    A=[a for a,n in F.items() if a not in M and n<=3000]
    with Pool(4) as p: V=dict(p.imap_unordered(job,A,chunksize=32))
    pickle.dump(V,open(os.environ['S']+'/lifts.pkl','wb')); print(len(V),sum(v is not None for v in V.values()))
