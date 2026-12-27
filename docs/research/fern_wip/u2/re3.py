from rd8 import *
def var(A,s):
    out=[]
    X='extern Gv g_01550c80_;'; k=s.index(X)+len(X); e=s.rindex('// as'); hd,b,tl=s[:k],s[k:e],s[e:]
    b0=b.index('{'); hd=hd.replace('struct Gv {','struct Gv { METH ')
    bs=[(b,''),(b[:b0+1]+' Gv* g = &g_01550c80_;'+b[b0+1:].replace('g_01550c80_.','g->'),''),(b[:b0+1]+' Gv& g = g_01550c80_;'+b[b0+1:].replace('g_01550c80_.','g.'),''),
     ('\nstatic inline Lp_%s& lq(Gv& g) { return g.lp; }\nstatic inline Q_%s& qq(Gv& g) { return g.q; }\n'%(A,A)+b.replace('g_01550c80_.lp','lq(g_01550c80_)').replace('g_01550c80_.q','qq(g_01550c80_)'),''),
     (b.replace('g_01550c80_.lp.','g_01550c80_.').replace('&g_01550c80_.q','g_01550c80_.qp()'),'N_%s* get() { return lp.get(); } void put(N_%s* n) { lp.put(n); } void* qp() { return &q; }'%(A,A)),
     (b.replace('g_01550c80_.lp.','g_01550c80_.lpp()->').replace('&g_01550c80_.q','g_01550c80_.qp()'),'Lp_%s* lpp() { return &lp; } void* qp() { return &q; }'%A)]
    for d in (X,'static Gv g_01550c80_;','static Gv g_01550c80_ = {{1}};','Gv g_01550c80_ = {{1}};','Gv g_01550c80_;'):
        for bb,m in bs: out.append(hd.replace(X,d).replace('METH',m)+bb+tl)
    return out
for A in ('00b3b30c','00b3bea0'):
    s=open(S+'/keep/qz_%s.cpp'%A).read() if 0 else None
    import re
    s=open(S+'/keep/qz_%s.cpp'%A).read()
    if 'extern Gv g_01550c80_;' not in s: s=s.replace('static Gv g_01550c80_;','extern Gv g_01550c80_;').replace('\nGv g_01550c80_;','\nextern Gv g_01550c80_;')
    V=var(A,s); r,D=bat.score(A,V,fl=['-O3']); print(r); g3(A,V)
