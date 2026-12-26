import sys,time,re,os,random
from nq4 import *
hd3=hd2.replace('u32 w72, w76, w80, mx, cv;','u32 w72, w76, w80; u32 mx, cv;')
k=int(sys.argv[1]); random.seed(k); sweep.flags(['-O3','-maltivec'])
b=dict(base); b['f']='t->f0 = x0;'; b['g']='t->f1 = x1;'; b['h']='t->f2 = x2;'
S0=['n mx cv eq s port f g h st a b c','mx cv st n s a eq b port f g h c','s mx cv eq port st n a b f g h c'][k].split()
def ev(q,v,i):
    h=hd3 if v else hd3.replace('volatile u32 w72','u32 w72').replace('volatile u64 st','u64 st')
    F.clear(); C('00b76218','P1RjP2Sp',h+' '.join(b[x] for x in q)+' return 0; }')
    r=sweep.one(('00b76218',7000+1000*k+i,'',F['00b76218'][0][1])); 
    if r[0]==0: sweep.keep(r[2],'00b76218'); print('KEPT',' '.join(q)); sys.exit()
    return r[0]
t=time.time(); cur=(ev(S0,1,0),S0,1); best=cur; seen=set(); i=0
while time.time()-t<95:
    q=cur[1][:]; v=cur[2]
    for _ in range(random.choice([1,1,2])):
        x=q.pop(random.randrange(len(q))); q.insert(random.randrange(len(q)+1),x)
    if random.random()<.1: v=1-v
    kx=(tuple(q),v)
    if kx in seen: continue
    seen.add(kx); i+=1; s=ev(q,v,i%900+1)
    if s<=cur[0] or random.random()<.03: cur=(s,q,v)
    if s<best[0]: best=(s,q,v)
print(best[0],' '.join(best[1]),best[2],i)
