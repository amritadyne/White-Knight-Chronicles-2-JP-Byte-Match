# generic climber: clm.py ADDR FILE FN SECS SEED OUT ; axes read from FILE.ax (python dict: {name:[alternatives]}, first = text in FILE)
import sys,os,random,time,re
import bat; from swd import *; from multiprocessing.pool import ThreadPool
S=os.environ['S'];A,F,FN,SECS,SEED,OUT=sys.argv[1:7]; s0=open(F).read(); AX=eval(open(F+'.ax').read()); T=bat.target(A); FL=os.environ.get('FL','-O2').split()
for k,v in AX.items(): assert s0.count(v[0])>=1,(k,v[0])
def mk(c):
    s=s0
    for i,k in enumerate(AX): s=s.replace(AX[k][0],'@@%d@@'%i)
    for i,k in enumerate(AX): s=s.replace('@@%d@@'%i,AX[k][c[k]])
    return s
def ev(t):
    i,c=t; r=compf(FN,i,mk(c),FL); return (bat.sc(T,r[1])+3*abs(len(r[1])-len(T)) if r!='x' else 9999),c
P=ThreadPool(int(os.environ.get('NT','4')));rnd=random.Random(int(SEED));t0=time.time();b0=dict((k,0) for k in AX);b0.update(eval(os.environ.get('ST','{}')))
L=[(0,b0)]+[(i+1,dict(b0,**{k:v})) for i,(k,v) in enumerate((k,v) for k in AX for v in range(len(AX[k])) if v!=b0[k])]
best=(99999,b0);seen=set();first=True
while time.time()-t0<float(SECS) and best[0]>0:
    R=P.map(ev,L)
    if first:
        first=False; print('base',R[0][0]); d={}
        for (sc,c) in R[1:]:
            k=[k for k in AX if c[k]!=b0[k]][0]; d.setdefault(k,[]).append(sc)
        print(d); e=[x for x in ERR[:1]]; print(e and e[0][-250:])
    for r in R:
        if r[0]<best[0]: print(r[0],{k:v for k,v in r[1].items() if v},flush=True)
        if r[0]<=best[0]: best=r
    L=[]
    for _ in range(400):
        if len(L)>=12: break
        c=dict(best[1])
        for k in rnd.sample(list(AX),min(len(AX),rnd.choice((1,2,2,3)))): c[k]=rnd.randrange(len(AX[k]))
        t=tuple(c.items())
        if t not in seen: seen.add(t);L.append((len(L),c))
    if not L: break
print(len(seen),best[0]); open(OUT,'w').write(mk(best[1]))
