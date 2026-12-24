import sys,re
import my8; from my8 import *
F.clear()
from mam import main
P=[];Q=[]
S1=['v->q = *(vf*)w;','p->u.i.e = id + 9;','p->u.s.d = 0;','p->u.s.c = 0;','p->n = 16;','p->t = 25;']
O1=[(0,1,2,3,4,5),(5,4,3,2,1,0),(4,0,5,1,3,2),(1,2,3,4,5,0),(1,3,2,4,5,0)]
for bump in ('for (u32 i = 0; i < e->n; i++) { BODY t++; p += 2; }','for (u32 i = 0; i < e->n; i++) { BODY p += 2; t++; }','for (u32 i = 0; i < e->n; i++, t++) { BODY p += 2; }','for (u32 i = 0; i < e->n; i++, t++, p += 2) { BODY }','for (u32 i = 0; i < e->n; i++, p += 2, t++) { BODY }','u32 i = 0; while (i < e->n) { BODY i++; t++; p += 2; }'):
 for o in O1:
  for ix in (0,1):
   if ix: b2=bump.replace(', t++','').replace(' t++;','').replace(' t++, ',' '); T1=T2='t[i]'
   b='u32 id = t->a; void* w = fn_00b5b3b0(o, t->b); '+' '.join(S1[k] for k in o).replace('v->q','*(vf*)(p + 1)')
   if ix: b=b.replace('t->','t[i].')
   l=(b2 if ix else bump).replace('BODY',b)
   Q.append(SA+HV+X3+'void f(C* c, void* o, u32 x) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); u32 z = e->n * 32; if (!c->b->fit(z)) c->grow(); Pk* p = (Pk*)c->b->get(z); %s Bf* q = c->b; q->set = false; q->cur = q->last + z; }'%l)
   for ho in ('if (!((1 << id) & m)) { k++; void* w = fn_00b5b3b0(o, t->b); BB p += 2; }','if (((1 << id) & m) == 0) { void* w = fn_00b5b3b0(o, t->b); BB p += 2; k++; }','if ((1 << id) & m) continue; k++; void* w = fn_00b5b3b0(o, t->b); Pk* y = p; p += 2; BC'):
    if bump.startswith('u32') or bump.count('p += 2')==0: continue
    fr='for (u32 i = 0; i < e->n; i++, t++) {' if 't++)' in bump else 'for (u32 i = 0; i < e->n; t++, i++) {' if 't++; p' in bump else None
    if not fr: continue
    bb=' '.join(S1[k] for k in o).replace('v->q','*(vf*)(p + 1)')
    b='%s u32 id = t->a; %s }'%(fr,ho.replace('BB',bb).replace('BC',bb.replace('p->','y->').replace('(p ','(y ')))
    if ix: b=b.replace(', t++','').replace('t++, ','').replace('t->','t[i].')
    P.append(SA+HV+X3+'void f(C* c, void* o, u32 x, u32 m) { De* e = fn_00b5b350(o, x); const It* t = fn_00b5b394(o, e); Pk* p = (Pk*)fn_00c62684(c, e->n * 32); u32 k = 0; %s Bf* q = c->b; q->set = false; q->cur = q->last + k * 32; }'%b)
C('00b02894','P1CPvjj',*P); C('00b06cfc','P1CPvj',*Q)
if __name__=='__main__': main()
