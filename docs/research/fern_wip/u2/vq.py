# neutral random walk: accept score<=LIM, many moves; prints wrong positions when 410/144 fixed
import sys,os
src=open(os.environ['S']+'/u2/vsb.py').read()
exec(open(os.environ['S']+'/u2/vs.py').read().split('P=ThreadPool(')[0])
LIM=int(os.environ.get('LIM','40'));P=ThreadPool(4);rnd=random.Random(SEED);t0=time.time()
AX2=dict((k,len(v)) for k,v in AX.items());AX2.update(site=0,un=3,pq=5,x1=2,x2=9,cp=5,ss=1,mm=3,ov=9)
cur=dict(B);best=9999;seen=set();hit=0;bh=9999
def ev2(t):
    i,c=t; r=compf('8insert_nE',i,full(c),['-O2'])
    if r=='x': return 9999,0,c
    o=r[1]; good=any(re.match(r'cmpw cr7,r28,r26',x) for x in o[405:415]) if len(o)>415 else 0
    return bat.sc(T,o)+3*abs(len(o)-len(T)),good,c
while time.time()-t0<SECS:
    L=[]
    while len(L)<12:
        c=dict(cur)
        for k in rnd.sample(list(AX2),rnd.choice((1,2,3,4))): c[k]=c[k]^(1<<rnd.randrange(12)) if k=='site' else rnd.randrange(AX2[k])
        t=tuple(c.items())
        if t not in seen: seen.add(t);L.append((len(L),c))
    for sc,g,c in P.map(ev2,L):
        if g:
            hit+=1
            if sc<bh: bh=sc; print('GOOD',sc,{k:v for k,v in c.items() if v},flush=True); open(S+'/%s_g.cpp'%NM,'w').write(full(c))
        if sc<best: best=sc; print(sc,flush=True); open(S+'/%s.cpp'%NM,'w').write(full(c))
        if (g and sc<=bh) or (not g and sc<=LIM): cur=c
    if best==0: break
print(len(seen),best,hit)
