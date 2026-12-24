import mx6; from mx6 import *
F.clear()
from mam import main
import itertools as it
UD='union V { struct { u32 x, y, z, w; } u; float f[4]; };\n'
for a,sig,args,t,vals in (('00b05294','P1Cjjjj','u32 x, u32 y, u32 w, u32 h',24,('u.x = x','u.y = y','u.z = h','u.w = w')),('00b05404','P1Cffff','float x, float y, float w, float h',32,('f[0] = x','f[1] = y','f[2] = w','f[3] = h'))):
  L=[]
  for pm in it.permutations(vals):
   for hd in it.permutations([T(t),N(16),'p->u.i.v = 0;']):
    for z in (0,1):
     v='V* d = (V*)(p + 1); '+' '.join('d->%s;'%x for x in pm); h=' '.join(hd)
     if z and hd[0]!=T(t): continue
     L.append(SA+HD+UD+'void f(C* c, %s) { if (!c->b->fit(32)) c->grow(); Bf* q = c->b; %s %s %s }'%(args,APS[0],(v+' '+h if z else h+' '+v),E(32)[0]))
  C(a,sig,*L)
NE=['if (!c->b->fit(N)) c->grow();','if (c->b->fit(N)) ; else c->grow();','do { if (c->b->fit(N)) break; c->grow(); } while (0);','while (!c->b->fit(N)) { c->grow(); break; }','c->need(N);','c->need2(N);','if (!c->fits(N)) c->grow();','if (!c->fit2(N)) c->grow();','Bf* b0 = c->b; if (!b0->fit(N)) c->grow();']
HN=HD.replace('n = new (fn_00b3258c(b, 16)) Nd; b->nw(); }','n = new (fn_00b3258c(b, 16)) Nd; b->nw(); } inline void need(u32 k) { if (b->fit(k)) return; grow(); } inline bool need2(u32 k) { if (!b->fit(k)) { grow(); return true; } return false; } inline bool fits(u32 k) const { return b->fit(k); } inline int fit2(u32 k) const { return b->fit(k) ? 1 : 0; }')
P=[];Q=[]
AG=[('Pk* p = (Pk*)c->b->get(16);','c->b'),('Pk* p = c->b->fit(16) ? (Pk*)c->b->get(16) : 0; if (!p) { c->grow(); p = (Pk*)c->b->get(16); }','c->b'),('Pk* p; if (c->b->fit(16)) p = (Pk*)c->b->get(16); else { c->grow(); p = (Pk*)c->b->get(16); }','c->b')]
for i,ne in enumerate(NE+['','']):
  ap=AG[0][0] if ne else AG[i-len(NE)+1][0]
  for cp in ('*r = *m;','r->a = m->a; r->b = m->b; r->c = m->c;'):
   for st in ('p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = VV; p->u.s.g = (u32)r;',):
    b='%s %s M3* r = (M3*)fn_00b32654(c->b, 48); %s %s Bf* q = c->b; q->set = false; q->cur = q->last + 16;'%(ne.replace('N)','16)'),ap,cp,st)
    P.append(SA+HN+VT+'void f(C* c, const M3* m, u32 v) { %s }'%b.replace('VV','v')); Q.append(SA+HN+VT+'void f(C* c, const M3* m) { %s }'%b.replace('VV','0'))
C('00b05574','P1CPK2M3j',*P); C('00b066c4','P1CPK2M3',*Q)
P=[]
for v in ('','volatile'):
 for f in ('m + c->b->f60 <= c->b->cur','!(m + c->b->f60 > c->b->cur)','c->b->cur >= m + c->b->f60','c->b->ok(m)'):
  for b in ('if (%s) { if (!c->b->fit(n)) c->grow(); return c->b->get(n); } c->grow(); return fn_00b3258c(c->b, n);','if (!(%s)) { c->grow(); return fn_00b3258c(c->b, n); } if (!c->b->fit(n)) c->grow(); return c->b->get(n);'):
   P.append(SA+HD2.replace('u32 cur;',v+' u32 cur;').replace('u32 f60;','u32 f60; inline bool ok(u32 m) const { u32 k = cur; return m + f60 <= k; }')+'void* f(C* c, u32 n, u32 m) { %s }'%(b%f))
C('00b04db4','P1Cjj',*P)
if __name__=='__main__': main()
