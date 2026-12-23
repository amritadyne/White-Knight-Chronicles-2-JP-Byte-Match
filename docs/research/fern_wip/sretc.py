import sys,os,struct,re,pickle; sys.path.insert(0,'tools')
from multiprocessing import Pool
from common import *
import lift as L
o=Original();F=load_functions();AR=L.arity_finder(o,F)
def job(a):
    n=F[a]
    try: r=L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n//4*4)),AR)
    except Exception: return a,None
    if r is None: return a,None
    c=r[1]
    h=len(re.findall(r'(?m)^ +(?:fn|stub)_[0-9a-f]{8}\(\(void\*\)\(\(&l(?:\.f_[0-9a-f]+)?\)\)',c))
    return a,(h,r) if h else None
if __name__=='__main__':
    M=set(int(l[:8],16) for l in open('/home/user/land/build/check_base25.log') if ' MATCH' in l)
    A=[a for a,n in F.items() if a not in M and n<=1000]
    with Pool(2) as p: V=[x for x in p.map(job,A,chunksize=32) if x[1]]
    print(len(A),len(V)); V.sort(key=lambda x:F[x[0]]); pickle.dump(V,open(os.environ['S']+'/sretc.pkl','wb'))
    from collections import Counter
    print(Counter(min(F[a]//128,8) for a,_ in V))
    for a,(h,r) in V[:60:12]: print('%08x'%a,F[a],h); print('\n'.join(str(x) for x in r[0])[:700]); print(r[1][:900]); print({k:v for k,v in list(r[2].items())[:3]})
