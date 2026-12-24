from mab import *; F.clear()
import mi1; F.clear()
from mam import main
import itertools as it
X=mi1.X; EN=mi1.EN; XU=mi1.XU; HH=mi1.HH
hd='struct Hd { Ro* r; int id; Qs* q; };\n'
P1=[];P2=[]
for e in EN:
 for oo in ('Ro* o = h->r;',):
  e2=(e%16).replace('O* o = h->o;',oo)
  for z in ('q->d = 0; q->c = 0; q->b = 0; q->a = 1;','q->a = 1; q->b = 0; q->c = 0; q->d = 0;'):
   for G in ('h->r = GET; h->id = *(int*)h->r;',):
    for inn in ('h->r->p = fn_00b32654(h->r, 528); fn_00b00ec4(h->r->p, gc);','Ro* r = h->r; r->p = fn_00b32654(r, 528); fn_00b00ec4(h->r->p, gc);','void* m = fn_00b32654(h->r, 528); h->r->p = m; fn_00b00ec4(h->r->p, gc);'):
     body='%s %s Qs* q = fn_00b3258c(h->r, 16); %s h->q = q; %s'
     P1.append(HH+hd+'void f(Hd* h) { fn_00b3d670(gm); %s }'%(body%(G.replace('GET','fn_00b3d44c(gm, 1)'),inn,z,e2)))
     P2.append(HH+hd+'void f(Hd* h, bool b) { %s }'%(body%(G.replace('GET','fn_00b3d44c(gm, b)'),'if (b) { '+inn+' }',z,e2)))
C('00b01cbc','P2Hd',*P1); C('00b01bf4','P2Hdb',*P2)
P=[]
KK='struct Pk : Hd { UV v; };\nstruct K { u16 id, ix; }; struct Tb { int x[3]; u16 n; };\nextern "C" Tb* fn_00b5b350(void*, void*); extern "C" K* fn_00b5b394(void*, Tb*); extern "C" void* fn_00b5b3b0(void*, u16);\n'
for e in EN:
 for q in ('p->b = 16; p->a = 25; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id + 9; p->v.v = *(V4*)w;','p->v.v = *(V4*)w; p->u.s.e = id + 9; p->u.s.d = 0; p->u.s.c = 0; p->b = 16; p->a = 25;','p->v.v = *(V4*)w; p->b = 16; p->a = 25; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id + 9;'):
  for dk in ('K* k = fn_00b5b394(a, t); Pk* p = (Pk*)fn_00c62684(h, (u16)(t->n * 32)); int c = 0; for (int i = 0; i < t->n; i++, k++)','Pk* p; K* k = fn_00b5b394(a, t); p = (Pk*)fn_00c62684(h, (u16)(t->n * 32)); u32 c = 0; for (int i = 0; i < t->n; ++i, ++k)','K* k = fn_00b5b394(a, t); Pk* p = (Pk*)fn_00c62684(h, (u16)(t->n * 32)); int c = 0; for (u16 i = 0; i < t->n; i++, k++)'):
   for cc in ('u32 id = k->id; if (mask & (1 << id)) continue; void* w = fn_00b5b3b0(a, k->ix); c++;','int id = k->id; if (mask & (1 << id)) continue; c++; void* w = fn_00b5b3b0(a, k->ix);'):
    P.append(XU+KK+'void f(H* h, void* a, void* b, u32 mask) { Tb* t = fn_00b5b350(a, b); %s { %s %s p++; } %s }'%(dk,cc,q,(e%0).replace('+ 0','+ c * 32')))
    P.append(XU+KK+'void f(H* h, void* a, void* b, u32 mask) { Tb* t = fn_00b5b350(a, b); %s { %s %s } %s }'%(dk,cc,q.replace('p->','p[c].').replace('p[c]','p[c - 1]'),(e%0).replace('+ 0','+ c * 32')))
C('00b02894','P1HPvS1_j',*P)
if __name__=='__main__': main()
