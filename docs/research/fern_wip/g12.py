from g9 import *
import sys
from concurrent.futures import ProcessPoolExecutor
T={a:bat.target(a) for a in ['00f2cb08','00f2d330']}
def w(j):
    a,t=j; r=one(a,t); return bat.sc(T[a],r[0]) if r[0] else 999
def run(a,mk,N,step=60):
    best=999
    with ProcessPoolExecutor(2) as p:
        for k in range(0,N,step):
            O=[mk(n) for n in range(k,k+step)]; sc=list(p.map(w,[(a,t) for t in O])); m=min(sc)
            if m<best: best=m; print(a,k+sc.index(m),m,flush=True); open(S+'/gm/best_%s.txt'%a,'w').write(O[sc.index(m)])
            if m==0: tr(a,O[sc.index(0)]); break
if __name__=='__main__':
    for pre in ['',F1,F1+F2]:
        run('00f2cb08',lambda n:HD+''.join('extern int p%d;'%i for i in range(n))+'\n'+CI+BI+pre+F3%v3[0],420)
