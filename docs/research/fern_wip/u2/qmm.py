import sys; AV=sys.argv[1:]; sys.argv=['x']
from qa import *
# qmm.py ADDR OP FORM NSTEP MSTEP [NMAX MMAX]: n declarations before the template, m locals of a second template instantiated after it
def src2(a,op,fo,n,m):
    p,q=setup(a,op); b=NU[fo]
    if op=='p': b=b.replace('class L> void','class L> inline void')
    if m:
        pad='template <class T> static inline void pad(T) { %s }\n'%''.join('int v%d; '%z for z in range(m))
        q=q.replace('void ff(',pad+'void ff(').rstrip(); assert q.endswith('}'); q=q[:-1]+' pad(0); }\n'
    return p+''.join('extern int d%d;'%z for z in range(n))+'\n'+b+q
def run2(a,op,fo,J):
    T=bat.target(a)
    def g(c):
        n,m=c; s=src2(a,op,fo,n,m); r=comp(n*3000+m,s); v=bat.sc(T,r[1]) if not isinstance(r,str) else 9999
        if v==0 and not os.path.exists(S+'/qs_%s.cpp'%a): open(S+'/qs_%s.cpp'%a,'w').write(s)
        return v,n,m
    with ThreadPoolExecutor(4) as ex: return sorted(ex.map(g,J))
if __name__=='__main__':
    a,op,fo=AV[:3]; ns,ms=int(AV[3]),int(AV[4]); nx,mx=(int(AV[5]),int(AV[6])) if len(AV)>5 else (509,509)
    R=run2(a,op,fo,[(n,m) for n in range(0,nx,ns) for m in range(0,mx,ms)]); print(a,fo,R[:8],flush=True)
