from mab import *; F.clear()
import mi2; F.clear()
from mam import main
import itertools as it
XU=mi2.XU; HH=mi2.HH; hd=mi2.hd; EN=mi2.EN; KK=mi2.KK
P1=[];P2=[]
for e in ('h->r->cur = h->r->beg + 16; h->r->b = false;','h->r->b = false; h->r->cur = h->r->beg + 16;','Ro* o = h->r; o->cur = o->beg + 16; o->b = false;','Ro* o = h->r; o->b = false; int c = o->beg + 16; o->cur = c;'):
  for z in ('Qs* q = fn_00b3258c(h->r, 16); q->d = 0; q->c = 0; q->b = 0; q->a = 1; h->q = q;','Qs* q = fn_00b3258c(h->r, 16); h->q = q; q->a = 1; q->b = 0; q->c = 0; q->d = 0;','Qs* q = fn_00b3258c(h->r, 16); q->b = 0; q->c = 0; q->d = 0; q->a = 1; h->q = q;','Qs* q = fn_00b3258c(h->r, 16); q->d = 0; q->a = 1; q->c = 0; q->b = 0; h->q = q;','h->q = fn_00b3258c(h->r, 16); h->q->a = 1; h->q->b = 0; h->q->c = 0; h->q->d = 0;','h->q = fn_00b3258c(h->r, 16); h->q->d = 0; h->q->c = 0; h->q->b = 0; h->q->a = 1;'):
   for mv in (0,1):
     inn='h->r->p = fn_00b32654(h->r, 528); fn_00b00ec4(h->r->p, gc);'
     G='h->r = GET; h->id = *(int*)h->r;'
     tail=z+' '+e if not mv else z.replace(' h->q = q;','',1)+' '+e+(' h->q = q;' if 'h->q = q;' in z else '')
     P1.append(HH+hd+'void f(Hd* h) { fn_00b3d670(gm); %s %s %s }'%(G.replace('GET','fn_00b3d44c(gm, 1)'),inn,tail))
     P2.append(HH+hd+'void f(Hd* h, bool b) { %s if (b) { %s } %s }'%(G.replace('GET','fn_00b3d44c(gm, b)'),inn,tail))
C('00b01cbc','P2Hd',*P1); C('00b01bf4','P2Hdb',*P2)
P=[]
for e in EN:
 for q in ('p->b = 16; p->a = 25; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id + 9; p->v.v = *(V4*)w;','p->v.v = *(V4*)w; p->u.s.e = id + 9; p->u.s.d = 0; p->u.s.c = 0; p->b = 16; p->a = 25;','p->v.v = *(V4*)w; p->b = 16; p->a = 25; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id + 9;'):
  for lp in ('for (u32 i = 0; i < t->n; i++, k++)',):
   for cc in ('u32 id = k->id; if (mask & (1 << id)) continue; c++; void* w = fn_00b5b3b0(a, k->ix);','int id = k->id; if (mask & (1 << id)) continue; void* w = fn_00b5b3b0(a, k->ix); c++;'):
    for form in range(4):
     if form==0: b=lp+' { %s %s p++; }'%(cc,q)
     if form==1: b=lp+' { %s %s }'%(cc.replace('c++;',''),q.replace('p->','p[c].')+' c++;')
     if form==2: b=lp+' { %s Pk* z = p++; %s }'%(cc,q.replace('p->','z->'))
     if form==3: b=lp+' { %s Pk* z = &p[c++]; %s }'%(cc.replace('c++;',''),q.replace('p->','z->'))
     P.append(XU+KK+'void f(H* h, void* a, void* b, u32 mask) { Tb* t = fn_00b5b350(a, b); K* k = fn_00b5b394(a, t); Pk* p = (Pk*)fn_00c62684(h, t->n * 32); int c = 0; %s %s }'%(b,(e%0).replace('+ 0','+ c * 32')))
C('00b02894','P1HPvS1_j',*P)
if __name__=='__main__': main()
