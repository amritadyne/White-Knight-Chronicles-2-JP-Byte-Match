import sys,os,itertools,random,time
SRC=open(os.environ['S']+'/u2/vq.py').read().split('while time.time()')[0]
exec(SRC)
one=[(k,v) for k in AX if k!='site' for v in range(len(AX[k])) if v!=B[k]]+[('site',B['site']^(1<<b)) for b in range(12)]+[(k,v) for k,n in dict(un=3,pq=5,x2=9,cp=5,mm=3,ov=9).items() for v in range(n) if v!=B[k]]
prs=[(a,) for a in one]+[(a,b) for a,b in itertools.combinations(one,2) if a[0]!=b[0]]
pr1=prs[:len(one)];pr2=prs[len(one):];random.Random(SEED).shuffle(pr2);prs=pr1+pr2
def g2(t):
    if time.time()-t0>SECS: return None
    i,m=t;c=dict(B)
    for k,v in m:c[k]=v
    a,b,_=ev2((i%9999,c)); return a,b,m,c
R=[x for x in P.map(g2,list(enumerate(prs))[:int(SECS*42)],chunksize=1) if x]; 
R.sort(key=lambda x:x[0]); print(len(prs),len(R),[x[:3] for x in R[:6]]); print([x[:3] for x in R if x[1]][:6])
open(S+'/%s.cpp'%NM,'w').write(full(R[0][3])); print({k:v for k,v in R[0][3].items() if v})
