# nsw.py ADDR FILE SYM FLAGS.. : sweep of the number of dummy declarations (env STEP, TL, NT, AT=marker text before which they go)
import sys,os,time,random; S=os.environ['S']; sys.path.insert(0,S); sys.path.insert(0,'tools')
import swd,bat
from multiprocessing.pool import ThreadPool
a,f,sy=sys.argv[1:4]; fl=sys.argv[4:] or ['-O2']; s=open(f).read(); T=bat.target(a); TL=float(os.environ.get('TL','100')); t0=time.time(); at=os.environ.get('AT'); k0=int(os.environ.get('K0','0'))
i=s.index(at) if at else 0
def ev(n):
    if time.time()-t0>TL: return None
    x=s[:i]+'typedef int '+','.join('pd%d'%q for q in range(n))+';\n'+s[i:] if n else s
    try: r=swd.compf(sy,k0+n+2000,x,fl); return (bat.sc(T,r[1]) if r!='x' else 9999,n)
    except TypeError: return (9998,n)
L=list(range(0,1021,int(os.environ.get('STEP','1')))); random.seed(1); random.shuffle(L)
R=[r for r in ThreadPool(int(os.environ.get('NT','4'))).map(ev,L,1) if r]; R.sort(); print(a,len(R),R[:6]); n=R[0][1]
open(S+'/nsw_%s.cpp'%a,'w').write(s[:i]+('typedef int '+','.join('pd%d'%q for q in range(n))+';\n' if n else '')+s[i:])
