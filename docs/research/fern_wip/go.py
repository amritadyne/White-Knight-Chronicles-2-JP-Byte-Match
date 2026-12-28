import os,re,sys,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; HF=['-O3','-fno-strict-aliasing','-fno-exceptions']; pool=ThreadPool(3)
def run(a,sy,J,fl,show=3):
    T=bat.target(a)
    def g(t):
        k,(x,n)=t
        try: q=swd.compf(sy,k,x,fl)
        except Exception: return (9997,n,k)
        try: return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
        except Exception: return (9998,n,k)
    R=sorted(pool.map(g,list(enumerate(J))),key=lambda r:(r[0],r[2])); print(a,len(J),*R[:show],'err',sum(r[0]>9000 for r in R),swd.ERR[-1:] if R[0][0]>9000 else '')
    open(S+'/x9_%s.cpp'%a,'w').write(J[R[0][2]][0]); return R
import random
def dd(s,n,kind=0):
    d=''.join('struct zz%d;'%i for i in range(n))+'\n'
    k=[m.end() for m in re.finditer(r'(?m)^#include.*\n',s)]; k=k[-1] if k else (s.index('\n')+1 if s.startswith('//') else 0)
    return s[:k]+d+s[k:]
NS=list(range(0,41))+[47,53,64,77,90,111,128,150,177,200,233,256,300,350,400,450,512,600,700,800,900,1000]
def decl(a,sy,x,fl,ns=NS): return run(a,sy,[(dd(x,n),n) for n in ns],fl,4)
