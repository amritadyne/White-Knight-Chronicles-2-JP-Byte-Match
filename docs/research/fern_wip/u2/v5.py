import sys,os,random,time
import vall; from vex2 import *
FL=[('00c3175c','struct %s { char a[32]; u32 b; };'),('00c32b8c','struct %s { u8 a[2]; u16 c; };'),('00c30a08','struct %s { u16 a[2]; };'),('00c2fec0','struct %s { u16 a[2]; };'),('00c31f48','struct %s { u16 a[2]; };')]
B0=dict(vall.B); T={a:bat.target(a) for a,_ in FL}; rnd=random.Random(int(os.environ.get('SEED','1')))
B0.update(eval(os.environ.get('ST','{}')))
KK=['site']*4+['ufn','uf','uc','des','fil','cb','grow','mid','old','sz','con','d1','pwp']
def src(c,a,v): vall.B.clear(); vall.B.update(c); return conv(fin(a,v),FN[a][1])
P=ThreadPool(int(os.environ.get("NT","4")));t0=time.time();res=[];cur=B0;seen=set();best=99
while time.time()-t0<float(os.environ.get('SECS','40')):
    J=[]
    while len(J)<8:
        c=dict(cur)
        for k in rnd.sample(KK,rnd.choice((1,2,2,3))): c[k]=c[k]^(1<<rnd.randrange(12)) if k=='site' else rnd.randrange(len(AX[k]))
        t=tuple(c.items())
        if t in seen: continue
        seen.add(t)
        try: J.append((c,src(c,*FL[0])))
        except AssertionError: pass
    def g(t):
        i,(c,s)=t; r=compf('8insert_nE',i,s,['-O2']); return bat.sc(T[FL[0][0]],r[1]) if r!='x' else 999
    for sc,(c,s) in zip(P.map(g,list(enumerate(J))),J):
        if sc<=4:
            q=[sc]
            for i,(a,v) in enumerate(FL[1:]):
                r=compf('8insert_nE',50+i,src(c,a,v),['-O2']); q.append(bat.sc(T[a],r[1]))
            if sum(q)<=best: best=sum(q);cur=c;print(q,{k:v for k,v in c.items() if v},flush=True)
            if best==0: sys.exit()
