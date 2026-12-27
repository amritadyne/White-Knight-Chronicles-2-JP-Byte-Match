import os
S=os.environ['S']
from rp1 import *
s=open(S+'/u2/last_00b402b8.cpp').read(); V=[]
o='u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc;'; assert o in s
t='if (r->busy) __asm__ volatile ("tw 31,1,1");'; assert t in s
L='void* p; while (!(p = al(r, n))) us(t); return p;'; assert L in s
AL='u32 p = (u32)as(q->r, q->n, 50);'; assert AL in s
for a in (o,'u32 e = r->e, w = r->w; u32* q = r->rp; u32 b = r->b, rd = r->rc;','u32 b = r->b, e = r->e, w = r->w; u32* q = r->rp; u32 rd = r->rc;','u32 w = r->w; u32 b = r->b, e = r->e; u32* q = r->rp; u32 rd = r->rc;','u32 b = r->b, w = r->w, e = r->e; u32* q = r->rp; u32 rd = r->rc;'):
 for l in (L,'for (;;) { void* p = al(r, n); if (p) return p; us(t); }','void* p = al(r, n); while (!p) { us(t); p = al(r, n); } return p;'):
  for al in (AL,'u32 p = (u32)asv(q->r, q->n, 50);','Jq* z = q; u32 p = (u32)as(z->r, z->n, 50);','R* r = q->r; u32 m = q->n; u32 p = (u32)as(r, m, 50);'):
   v=s.replace(o,a).replace(L,l).replace(AL,al)
   i=v.index('struct Cb {'); v=v[:i]+'static inline void* asv(volatile R* r, u32 n, int t) { return as((R*)r, n, t); }\n'+v[i:]
   V.append(v)
go('00b402b8',V)
