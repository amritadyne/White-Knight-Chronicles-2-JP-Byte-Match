import pe2,pe1
from pe1 import *
O=pe2.F and dict(pe2.F); F.clear()
RG2=RG.replace('B* pv; };','B* pv; u32 dat[4]; };').replace('struct R {','struct R { B* sub(B* b, u32 k) { return b; }').replace(' B* sub(B* b, u32 k) { return b; }','')
B1='u32 s = b->sz; u32 u = used; if (likely(s > n)) { used = u - n; b->sz -= n; n = 0; } else { used = u - s; @a }'
AR=['n -= s; b->sz = 0; if (b != &b0) { p->pv = 0; cap -= b->cap; al->v1(b, tag, 0, 0); hd = p; }','b->sz = 0; n -= s; if (b != &b0) { cap -= b->cap; p->pv = 0; al->v1(b, tag, 0, 0); hd = p; }','b->sz = 0; n -= s; if (b != &b0) { fr(b, p); }']
FR='void fr(B* b, B* p) { cap -= b->cap; p->pv = 0; al->v1(b, tag, 0, 0); hd = p; }\n'
SH=[]
for ar in AR:
  for z in (B1.replace('@a',ar),B1.replace('u32 u = used; ','').replace('= u - n','-= n').replace('= u - s','-= s').replace('@a',ar),B1.replace('u32 s = b->sz; u32 u = used;','u32 u = used; u32 s = b->sz;').replace('@a',ar)):
    SH+=['B* b = hd; while (b != 0 && n != 0) { B* p = b->nx; '+z+' b = p; }','B* b = hd; while (b != 0 && n != 0) { u32 u0; B* p; '+z.replace('u32 u = used;','u32 u = used; p = b->nx;')+' b = p; }']
def fix(s): return s.replace(RG,RG2.replace('void shrink',FR+'void shrink'))
EN=['void shrink(u32 n) { if (unlikely(n == 0)) return;','void shrink(u32) { u32 n = used; if (unlikely(n == 0)) return;']
for a in ('00acb8b8','00acbd88','00acecb0'):
    for e in EN: add(a,V(fix(dt(a)).replace(EN[0],e),[''],SH,['fn_00ab6ca0(this, 0x10000100, 3); ' if a=='00acb8b8' else '']))
a='00accbb4'
for e in EN: add(a,V(fix(P+AL+RG+X(a,'void fn_00ae2484(void*)','void fn_00adeb80(void*)','void fn_00adead4(void*)')+TV).replace(EN[0],e)+'void f(T* t, bool k) { bool o = false; void* w = t->rw; if (@2) { fn_00adeb80(w); o = true; } @0 t->r.shrink(t->r.used); fn_00ae2484(t->q); if (o) fn_00adead4(w); }',['t->f1 = 0;'],SH,['!k','k']))
a='00ad54e4'; F[a]=[x.replace('!(o->fl & 0x400)','o->fl & 0x400') for x in O[a]]
a='00ace2e8'; F[a]=[]
for x in O[a]:
    if 'n <= to' not in x: continue
    h=x[:x.index('E x;')]; t=x[x.index('}\nint f('):]
    F[a]+=[h+y+t for y in ('E x = *p; while (p != q) { p += d; p[-d] = *p; } *q = x; ','E x = *p; E* c = p; while (c != q) { c += d; *(c - d) = *c; } *q = x; ','E x = *p; for (; p != q; p += d) *p = p[d]; *q = x; ','E x = *p; for (E* c = p + d; p != q; c += d) { *(c - d) = *c; p = c; } *q = x; ')]
if __name__=='__main__': run(1000)
