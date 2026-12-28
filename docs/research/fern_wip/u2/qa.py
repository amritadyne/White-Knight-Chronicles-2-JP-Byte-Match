import sys; av=sys.argv[1:]; sys.argv=['x']
from qp2 import *
# qa.py K ADDR...: every op/form of the right length, K dummy locals, step K
K=int(av[0]) if av else 5; FO=['dx','gx','dpl','gpl','amgx','amdx','amswg','amgpl','amswf','jd','ji','y','amdpl']
def setup(a,op):
    if op=='p': d,s=Z[a]; return PRE+d,Q.replace('O()','cmpf').replace('void ff',s+'\nvoid ff')
    return PRE+build(a,int(op),'do','x')[0],Q
def src(a,op,fo,k,n):
    p,q=setup(a,op); b=NU[fo].replace('int i, j;','int i, j; '+''.join('int u%d; '%z for z in range(k))).replace('int j, i;','int j, i; '+''.join('int u%d; '%z for z in range(k)))
    if op=='p': b=b.replace('class L> void','class L> inline void')
    return p+''.join('extern int d%d;'%z for z in range(n))+'\n'+b+q
def run(a,op,fo,k,ns):
    T=bat.target(a)
    def g(n):
        s=src(a,op,fo,k,n); r=comp(n,s); v=bat.sc(T,r[1]) if not isinstance(r,str) else 9999
        if v==0 and not os.path.exists(S+'/qs_%s.cpp'%a): open(S+'/qs_%s.cpp'%a,'w').write(s)
        return v,n
    with ThreadPoolExecutor(4) as ex: return sorted(ex.map(g,ns))
if __name__=='__main__':
    seen={}
    for a in av[1:]:
        T=bat.target(a); ops=['p'] if a in Z else range(20); B=[]
        for op in ops:
            for fo in FO:
                try: r=comp(5000,src(a,op,fo,K,0))
                except Exception: continue
                if isinstance(r,str) or len(r[1])!=len(T): continue
                h=str(r[1]);
                R=run(a,op,fo,K,range(0,1021,K)); B.append((R[0],op,fo))
                if R[0][0]==0: break
            if B and min(B)[0][0]==0: break
        B.sort(key=lambda z:z[0]); print(a,B[:5],flush=True)
