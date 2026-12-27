import os
S=os.environ['S']
from rp1 import *
b=open(S+'/u2/last_00b40030.cpp').read(); i=b.index('static inline u32 m0()'); H=b[:i]; V=[]
AL='u32 p = (u32)as(q->r, q->n, 50); fn_00bcdf90(&q->c, p, q->n, 0);'
for cm in ('{ if (r->busy && r->sz >= n) ; else TR r->w += n; if (r->e == r->w) r->w = r->b; Z }',):
 for z in ('r->sz = 0; r->busy = 0;','r->busy = 0; r->sz = 0;'):
  for cap in ('if (q->q < cur) TR','if (!(cur <= q->q)) TR'):
   for tail in ('if (q->c.c != cur) { Cb t; fn_00bcdf90(&t, old, 20, 0); fn_00ae3564(&t, q->c.c - q->r->b + q->r->x4); }','if (q->c.c != cur) { Cb t; fn_00bcdf90(&t, old, 20, 0); R* r = q->r; fn_00ae3564(&t, q->c.c - r->b + r->x4); }'):
    for sg in ('Jq* q','volatile Jq* q_c'):
     for m in (0,1):
      J='struct Jq { R* r; u32 n; Cb c; u32 q; }; static inline void cq(R* r, u32 n) %s\n'%cm.replace('Z',z)
      if m: J=J.replace('u32 q; };','u32 q; };').replace('Cb c; u32 q;','Cb c; u32 q;')
      b=('Cb* c = &q->c; if (n) { if (n + c->c <= c->e) {} }' if 0 else '')
      body='if (n) fn_00bcdf70(&q->c, q->r->id, q->c.c); u32 old = q->c.c; fn_00bcdf50(&q->c, 1); u32 cur = q->c.c; '+cap.replace('q->q','q->c.e')+' if (n) ; cq(q->r, cur - q->n0()); '+AL+' '+tail
      body=body.replace('cur - q->n0()','cur - q->c.b')
      V.append((H+J+'@void f(%s, u32 n) { %s%s }\n// as ._Z1fP%s2Jqj 00b402b8\n'%(sg,'Jq* q = (Jq*)q_c; ' if '_c' in sg else '',body,'V' if 'vol' in sg else '')))
V=[v.replace('@','') for v in V]
open(S+'/u2/b402.txt','w').write(V[0]); go('00b402b8',V)
