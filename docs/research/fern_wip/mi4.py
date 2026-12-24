from mab import *; F.clear()
import mi2; F.clear()
from mam import main
import itertools as it
XU=mi2.XU; HH=mi2.HH; EN=mi2.EN; KK=mi2.KK
P1=[];P2=[]
for st in ('b = false; cur = beg + n;','cur = beg + n; b = false;'):
 for z in ('q->d = 0; q->c = 0; q->b = 0; q->a = 1;','q->a = 1; q->b = 0; q->c = 0; q->d = 0;','q->a = 1; q->d = 0; q->c = 0; q->b = 0;'):
  for form in range(6):
   H2=HH.replace('bool b; char z[48]; void* p; };','bool b; char z[48]; void* p; void end(u32 n) { %s } };'%st)
   hd='struct Hd { Ro* r; int id; Qs* q; void end(u32 n) { r->end(n); } };\n'
   inn='h->r->p = fn_00b32654(h->r, 528); fn_00b00ec4(h->r->p, gc);'
   t={0:'Qs* q = fn_00b3258c(h->r, 16); %s h->q = q; h->end(16);',1:'h->q = mk(h->r);',2:'Qs* q = mk2(h->r); h->q = q; h->r->end(16);',3:'Qs* q = fn_00b3258c(h->r, 16); %s h->r->end(16); h->q = q;',4:'g(h);',5:'h->q = mk3(h);'}[form]
   if '%s' in t: t=t%z
   pre=H2+hd+'static inline Qs* mk(Ro* r) { Qs* q = fn_00b3258c(r, 16); %s r->end(16); return q; }\nstatic inline Qs* mk2(Ro* r) { Qs* q = fn_00b3258c(r, 16); %s return q; }\nstatic inline Qs* mk3(Hd* h) { Qs* q = fn_00b3258c(h->r, 16); %s h->r->end(16); return q; }\nstatic inline void g(Hd* h) { Qs* q = fn_00b3258c(h->r, 16); %s h->q = q; h->r->end(16); }\n'%(z,z,z,z)
   G='h->r = GET; h->id = *(int*)h->r;'
   P1.append(pre+'void f(Hd* h) { fn_00b3d670(gm); %s %s %s }'%(G.replace('GET','fn_00b3d44c(gm, 1)'),inn,t))
   P2.append(pre+'void f(Hd* h, bool b) { %s if (b) { %s } %s }'%(G.replace('GET','fn_00b3d44c(gm, b)'),inn,t))
C('00b01cbc','P2Hd',*P1); C('00b01bf4','P2Hdb',*P2)
P=[]
K2=KK.replace('extern "C" void* fn_00b5b3b0','extern "C" V4* fn_00b5b3b0')
for e in EN:
 for q in ('p->v.v = *w; p->u.s.e = id + 9; p->u.s.d = 0; p->u.s.c = 0; p->b = 16; p->a = 25;','p->v.v = *w; p->b = 16; p->a = 25; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id + 9;','p->v.v = *w; p->u.s.e = id + 9; p->u.s.d = 0; p->u.s.c = 0; p->a = 25; p->b = 16;'):
   for w in ('*w','q4','I'):
     b='{ int id = k->id; if (mask & (1 << id)) continue; c++; %s p++; }'%(('V4* w = fn_00b5b3b0(a, k->ix); ' if w=='*w' else 'V4 q4 = *fn_00b5b3b0(a, k->ix); ' if w=='q4' else '')+q.replace('*w',{'I':'*fn_00b5b3b0(a, k->ix)'}.get(w,w)))
     P.append(XU+K2+'void f(H* h, void* a, void* b, u32 mask) { Tb* t = fn_00b5b350(a, b); K* k = fn_00b5b394(a, t); Pk* p = (Pk*)fn_00c62684(h, t->n * 32); int c = 0; for (u32 i = 0; i < t->n; i++, k++) %s %s }'%(b,(e%0).replace('+ 0','+ c * 32')))
C('00b02894','P1HPvS1_j',*P)
if __name__=='__main__': main()
