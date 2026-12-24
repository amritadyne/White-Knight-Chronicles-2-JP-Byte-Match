import mx7; from mx7 import *
F.clear()
from mam import main
import itertools as it
L=[]
for pm in it.permutations(('a = x','b = y','c = h','d = w')):
   for hd in (['p->u.i.v = 0;',T(24),N(16)],['p->u.i.v = 0;',N(16),T(24)],[T(24),N(16),'p->u.i.v = 0;'],[N(16),'p->u.i.v = 0;',T(24)]):
     v='Dd* d = (Dd*)(p + 1); '+' '.join('d->%s;'%x for x in pm); h=' '.join(hd)
     L.append(SA+HD+'void f(C* c, u32 x, u32 y, u32 w, u32 h) { if (!c->b->fit(32)) c->grow(); Bf* q = c->b; %s %s %s }'%(APS[0],h+' '+v,E(32)[0]))
C('00b05294','P1Cjjjj',*L)
P=[]
for v in ('volatile','',):
 for g in ('u32 k = c->b->cur; if (m + c->b->f60 > k)','u32 k = c->b->cur; m += c->b->f60; if (m > k)','Bf* b = c->b; u32 k = b->cur; if (m + b->f60 > k)'):
  for b in ('%s { c->grow(); return fn_00b3258c(c->b, n); } if (!c->b->fit(n)) c->grow(); return c->b->get(n);',):
   for d in ('n + (cur + 256) < cap','cur + 256 + n < cap'):
    P.append(SA+HD2.replace('u32 cur;',v+' u32 cur;').replace('n + (cur + 256) < cap',d)+'void* f(C* c, u32 n, u32 m) { %s }'%(b%g))
C('00b04db4','P1Cjj',*P)
VT2='typedef vector float vf; struct M2 { vf a, b; }; struct M3 { vf a; M2 p; };\nextern "C" void* fn_00b32654(Bf*, u32);\n'
P=[];Q=[]
NF=['if (!c->b->fit(16)) c->grow(); Pk* p = (Pk*)c->b->get(16);','Pk* p = 0; if (c->b->fit(16)) p = (Pk*)c->b->get(16); if (!p) { c->grow(); p = (Pk*)c->b->get(16); }','if (__builtin_expect(!c->b->fit(16), 0)) c->grow(); Pk* p = (Pk*)c->b->get(16);','goto a; g: c->grow(); goto k; a: if (!c->b->fit(16)) goto g; k: Pk* p = (Pk*)c->b->get(16);','Pk* p; while (1) { if (c->b->fit(16)) { p = (Pk*)c->b->get(16); break; } c->grow(); p = (Pk*)c->b->get(16); break; }','Pk* p = (Pk*)c->al(16);','Pk* p = (Pk*)c->al2(16);']
HN2=HD.replace('n = new (fn_00b3258c(b, 16)) Nd; b->nw(); }','n = new (fn_00b3258c(b, 16)) Nd; b->nw(); } inline void* al(u32 k) { if (!b->fit(k)) grow(); return b->get(k); } inline void* al2(u32 k) { if (b->fit(k)) return b->get(k); grow(); return b->get(k); }')
for ne in NF:
  for cp in ('*r = *m;','r->a = m->a; r->p = m->p;'):
   for st in ('p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = VV; p->u.s.g = (u32)r;',):
    b='%s M3* r = (M3*)fn_00b32654(c->b, 48); %s %s Bf* q = c->b; q->set = false; q->cur = q->last + 16;'%(ne,cp,st)
    P.append(SA+HN2+VT2+'void f(C* c, const M3* m, u32 v) { %s }'%b.replace('VV','v')); Q.append(SA+HN2+VT2+'void f(C* c, const M3* m) { %s }'%b.replace('VV','0'))
C('00b05574','P1CPK2M3j',*P); C('00b066c4','P1CPK2M3',*Q)
if __name__=='__main__': main()
