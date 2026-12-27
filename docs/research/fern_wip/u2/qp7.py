exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
from clm import climb
best=99
for pt in ('u32','void*'):
 for al in ('if (hi - lo < n) return 0; hi -= n; return b + hi;','if (hi - lo < n) return 0; hi -= n; return hi + b;','void* r = 0; if (hi - lo >= n) { hi -= n; r = (void*)(b + hi); } return (u32)r;','u32 r = 0; if (n <= hi - lo) { hi -= n; r = hi + b; } return r;'):
  for e in (0,1):
   h='#include "wkc2.h"\nstruct N { %s a; u32 b; %s c; u32 d, e, f; N* n; }; struct S { int x; u32 b; int y; u32 lo, hi; char z[36]; N* l; u32 k; u32 al(u32 n) { %s } };\n'%(pt,pt,al)
   L=['p->a = a;','p->b = b;','p->c = d;','p->d = c;','p->e = e;','p->f = f;','p->n = 0;','s->l->n = p;','s->l = p;','s->k += b;']
   if e: L=L[:3]+L[3:6][::-1]+L[6:]
   src=h+'void f(S* s, %s a, u32 b, u32 c, %s d, u32 e, u32 f) { N* p = (N*)s->al(sizeof(N)); @@ }\n// as ._Z1fP1SjjjjjjX 00b332a4\n'%(pt,pt)
   b,z=climb('00b332a4',src,L,5,seed=e)
   if b<best: best=b; open(S+('/keep/hj_%s.cpp' if b else '/gm/u2_%s.cpp')%'00b332a4','w').write(z)
   if b==0: raise SystemExit
