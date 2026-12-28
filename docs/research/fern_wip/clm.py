# clm.py ADDR FILE SYM FLAGS... : steepest climb with every single parameter copy / handle / small change; env TL
import os,sys; sys.argv0=sys.argv; A=sys.argv
S=os.environ['S']; sys.path.insert(0,S)
from go import *
import time
src=open(S+'/tyw3.py').read(); i=src.index('def cands(s):'); j=src.index('import subprocess',i); exec(src[i:j].replace('re.finditer','re.finditer'),globals()) if 0 else None
TY=['u32','int','void*','char*','int*','float*','u16*']
exec(src[i:j],globals())
i=src.index('PD=re.compile'); j=src.index('for b,fl,f,a,s,sy in L:'); exec(src[i:j],globals())
a,f,sy=A[1:4]; fl=A[4:] or ['-O2']; T=bat.target(a); cs=open(f).read(); t0=time.time(); TL=float(os.environ.get('TL','100')); pl=ThreadPool(int(os.environ.get('NT','3')))
def ev(t):
    try: q=swd.compf(sy,400+t[0]%300,t[1],fl); return bat.sc(T,q[1]) if q!='x' else 9999
    except Exception: return 9998
random.seed(int(os.environ.get('SEED','1')))
cur=ev((0,cs)); print('start',cur); seen={cs}; stage=0
while cur and time.time()-t0<TL:
    C=[]
    if stage==0: C=pc(cs)
    elif stage==1: C=cands(cs)
    elif stage==2: C=[x.replace('HNAME','h9_') for x in hc(cs)]
    else:
        for _ in range(60):
            x=mut(cs)
            if x not in seen: C.append(x)
    C=[x for x in dict.fromkeys(C) if x not in seen]
    if len(C)>400: C=random.sample(C,400)
    got=False
    for k in range(0,len(C),60):
        if time.time()-t0>TL: break
        ch=C[k:k+60]; R=pl.map(ev,list(enumerate(ch))); seen.update(ch)
        m=min(range(len(ch)),key=lambda q:(R[q],random.random()))
        if R[m]<cur or (stage==3 and R[m]==cur):
            if R[m]<cur: print(int(time.time()-t0),'stage',stage,cur,'->',R[m],flush=True); got=True; open(S+'/clm_%s.cpp'%a,'w').write(ch[m])
            cur=R[m]; cs=ch[m]; break
    stage=0 if got else min(stage+1,3)
print('end',cur,int(time.time()-t0))
