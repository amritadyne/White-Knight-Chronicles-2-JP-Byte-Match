from h69 import *
T={}
b=open('build/try/ke/s_fn.cpp').read(); import re
g0='G* m = M; if (!stub_0045e48c(m)) return 0; R t, t2; int lo = 0; int hi = m->n - 1; u8 sw; '; assert g0 in b
b=b.replace('extern G* M;','extern G* M;\nstatic inline R* atp(int i) { return &M->list[i]; }\nstatic inline R* atq(G* g, int i) { return &g->list[i]; }\nstatic inline R* atr(R* l, int i) { return &l[i]; }\nstatic inline G* inst() { return M; }')
P=['&M->list[X]','atp(X)','atq(M, X)','atr(M->list, X)','&inst()->list[X]','atq(inst(), X)','atr(inst()->list, X)','M->list + X']
C=['R* p = @;','R* r = @; R* p = r;','G* g = M; R* p = @g;','int s = lo; int s2 = s; R* p = @s;','G* g = M; int s = lo; R* p = @gs;','u32 s = lo; R* p = @s;','int s = lo; G* g = M; R* p = @gs;','R* p; p = @;']
Gs=[('',g0,' return 1; }'),]
W=[g0+'|return 1; }','G* m = M; bool ok = stub_0045e48c(m); int ret = 0; if (ok) { R t, t2; int lo = 0; int hi = m->n - 1; u8 sw; |ret = 1; } return ret; }','G* m = M; int ret; bool ok = stub_0045e48c(m); ret = 0; if (!ok) return ret; R t, t2; int lo = 0; int hi = m->n - 1; u8 sw; |ret = 1; return ret; }','G* m = M; if (stub_0045e48c(m)) { R t, t2; int lo = 0; int hi = m->n - 1; u8 sw; |return 1; } return 0; }','G* m = M; bool ok = stub_0045e48c(m); if (!ok) return ok; R t, t2; int lo = 0; int hi = m->n - 1; u8 sw; |return 1; }']
q0='R* p = &M->list[lo];'; assert q0 in b
rt=['bool','int']
for (i,p),(j,c),(k,w),t,s1 in itertools.product(enumerate(P),enumerate(C),enumerate(W),rt,(0,1)):
    x=c.replace('@gs',p.replace('inst()','g').replace('M','g').replace('X','s')).replace('@g',p.replace('inst()','g').replace('M','g').replace('X','lo')).replace('@s',p.replace('X','s')).replace('@',p.replace('X','lo'))
    if 'atp' in p and 'g =' in c: continue
    if s1:
        if 'int s' not in c and 'u32 s' not in c: continue
    h,e=w.split('|')
    y=b.replace(q0,x).replace(g0,h).replace('return 1; }',e,1).replace('static inline bool sort_it',f'static inline {t} sort_it')
    if s1: y=y.replace('int i = lo + 1','int i = s + 1')
    T[f'{i}{j}{k}{t[0]}{s1}']=y
T={k:v.replace('noinline)) bool stub','noinline, pure)) bool stub') for k,v in T.items()}
r=[];K=list(T)
for i in range(0,len(K),240): r+=E3(0x462968,{k:T[k] for k in K[i:i+240]})
r.sort(); print(len(r),[(x[0],x[1]) for x in r[:10]]); open('build/try/ke/sp_g.cpp','w').write(T[r[0][1]])
d={}
for x in r: d.setdefault(x[1][:2],x[0]); d.setdefault('g'+x[1][2:4],x[0])
print(sorted(d.items(),key=lambda z:z[1])[:16])
