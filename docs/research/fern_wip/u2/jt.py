# jt.py SECS SEED ADDR...: one template key scored jointly over several members
import sys; QR9=sys.argv[1:]; sys.argv=['x','1']
import fz,math,time; from fz import *
secs,seed=float(QR9[0]),int(QR9[1]); AA=QR9[2:]; rnd=random.Random(seed); t0=time.time()
T0=bat.target; TG={a:T0(a) for a in AA}; F={a:wrap(ext(fr.frq(a))) for a in AA}
ax=[list(x) for x in fr.AXR+[dict.fromkeys(range(len(x))) for x in (MS,ES,IS)]+[dict.fromkeys(v) for v in AXW.values()]]; n=len(ax)
C={}; best={a:9999 for a in AA}
def one(j):
    q,k,a=j; s=F[a](k)
    if s is None: return 9999
    r=compf('00bd4e7c',q,s,['-O2']); return 9999 if isinstance(r,str) else bat.sc(TG[a],r[1])
def ev(ks):
    ks=[k for k in dict.fromkeys(ks) if k not in C]; J=[(i*len(AA)+x,k,a) for i,k in enumerate(ks) for x,a in enumerate(AA)]
    V=list(ex.map(one,J))
    for i,k in enumerate(ks):
        v=V[i*len(AA):(i+1)*len(AA)]; C[k]=(sum(math.log1p(min(x,400)) for x in v),tuple(v))
        for a,x in zip(AA,v):
            if x<best[a]:
                best[a]=x
                open(S+'/b5_%s.txt'%a,'a').write(repr(k)+'\n')
                if x==0: open(S+'/fam_%sj_000.cpp'%a,'w').write(F[a](k)); print('ZERO',a,flush=True)
K=[]
for q in AA:
    for p in ('','z'):
        f=S+'/b5_%s%s.txt'%(q,p)
        if os.path.exists(f): K+=[ast.literal_eval(l) for l in open(f)]
f=S+'/b5_joint.txt'
if os.path.exists(f): K=[ast.literal_eval(l) for l in open(f)]+K
K=list(dict.fromkeys(k+('-',)*max(0,17-len(k))+(0,)*(n-max(17,len(k))) for k in K)); K=[k for k in K if len(k)==n]
with ThreadPoolExecutor(4) as ex:
    pool=K[:60]+rnd.sample(K,min(len(K),60)); i=0
    while i<len(pool) and time.time()-t0<secs*.5: ev(pool[i:i+12]); i+=12
    while time.time()-t0<secs:
        R=sorted(C,key=lambda k:C[k][0])[:16]; J=[]
        while len(J)<12:
            k=list(rnd.choice(R[:rnd.choice((3,8,16))]))
            if rnd.random()<.3:
                o=rnd.choice(R)
                k=[rnd.choice((x,y)) for x,y in zip(k,o)]
            for _ in range(rnd.choice((1,1,2,3,4))): x=rnd.randrange(n); k[x]=rnd.choice(ax[x])
            if (k[0]=='A')!=(k[3]=='A'): k[0]=k[3]='A'
            if tuple(k) not in C: J.append(tuple(k))
        ev(J)
R=sorted(C,key=lambda k:C[k][0])
open(f,'w').write(''.join(repr(k)+'\n' for k in R[:40])); print(len(C),AA); [print(round(C[k][0],1),C[k][1],k) for k in R[:3]]; print(best)
