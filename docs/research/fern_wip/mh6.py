from mab import *; F.clear()
import mh3, mb2; F.clear()
from mam import main
import itertools as it
X=mh3.X; EN=mh3.EN
C('00b02d7c','P1HiS0_',*mb2.pk(3))
P=[]
for e in EN:
  for q in ('p->u.i.e = id; p->u.i.v = 0; p->a = 15; p->b = 16;','p->a = 15; p->b = 16; p->u.i.v = 0; p->u.i.e = id;','p->a = 15; p->b = 16; p->u.i.e = id; p->u.i.v = 0;'):
    for c in ('p->v = *v;','p->v.x = v->x; p->v.y = v->y; p->v.z = v->z; p->v.w = v->w;'):
      P.append(X+'struct Pk : Hd { V v; };\nvoid f(H* h, int id, V* v) { Pk* p = (Pk*)fn_00c62684(h, 32); %s %s %s }'%(q,c,e%32))
C('00b02b08','P1HiP1V',*P)
XU=X.replace('struct Hd {','union UV { V4 v; };\nstruct Hd {')
P=[]
for o in it.permutations(('p->a = 25;','p->b = 16;','p->v.v = VC;','p->u.s.e = id + 9;','p->u.s.c = 0;','p->u.s.d = 0;')):
  if o.index('p->v.v = VC;')<o.index('p->u.s.e = id + 9;') and o.index('p->u.s.c = 0;')<o.index('p->u.s.d = 0;'):
   for vc in ('*(V4*)d','((UV*)d)->v'):
    P.append(XU+'struct Pk : Hd { UV v; };\nvoid f(H* h, int id, V* s) { V* d = (V*)fn_00b32654(h->o, 16); d->x = s->x; d->y = s->y; d->z = s->z; d->w = s->w; Pk* p = (Pk*)fn_00c62684(h, 32); %s %s }'%(' '.join(o).replace('VC',vc),EN[1]%32))
C('00b027c4','P1HiP1V',*P)
F['00b027c4']+=[(k+'z',s.replace('d->x = s->x; d->y = s->y; d->z = s->z; d->w = s->w;','*d = *s;')) for k,s in F['00b027c4']]
F['00b03420']=[(k,s.replace('00b027c4','00b03420')) for k,s in F['00b027c4']]
P=[]
for e in EN:
 for q in ('p->a = 19; p->b = z; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id; p->u.s.g = (int)d;','p->u.s.e = id; p->u.s.g = (int)d; p->u.s.c = 0; p->u.s.d = 0; p->b = z; p->a = 19;'):
  for m,z,g in (('(z + 16) & ~15','m & ~15','z + 16'),('z + 16','m & ~15','z + 16'),('t & ~15','m & ~15','t')):
   dd='int t = z + 16; ' if 't' in (g,) else ''
   P.append(X+'typedef Hd Pk;\nvoid f(H* h, int id, void* s, int n) { u32 m = n * 4; int z = %s; %s Pk* p = (Pk*)fn_00c62684(h, %s); void* d = fn_00b32654(h->o, m); fn_00bc8580(d, s, m); %s fn_00bc8580(p + 1, d, z & ~15); %s }'%(z,dd,m,q,(e%0).replace('+ 0','+ '+g)))
C('00b030b0','P1HiPvi',*P)
P=[]
for e in EN:
 for q in ('p->a = 25; p->b = 16; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = k + 9; p->v.v = *(V4*)w;','p->v.v = *(V4*)w; p->u.s.e = k + 9; p->u.s.d = 0; p->u.s.c = 0; p->b = 16; p->a = 25;'):
  for l in ('for (u32 i = 0; i < t->n; i++, k++)','for (int i = 0; i < t->n; i++, k++)'):
   for cc in ('if (mask & (1 << k->id)) continue;','if ((mask & (1 << k->id)) == 0)'):
    P.append(XU+'struct Pk : Hd { UV v; };\nstruct K { u16 id, ix; }; struct Tb { int x[3]; u16 n; };\nextern "C" Tb* fn_00b5b350(void*, void*); extern "C" K* fn_00b5b394(void*, Tb*); extern "C" void* fn_00b5b3b0(void*, u16);\nvoid f(H* h, void* a, void* b, u32 mask) { Tb* t = fn_00b5b350(a, b); K* k = fn_00b5b394(a, t); Pk* p = (Pk*)fn_00c62684(h, (u16)(t->n * 32)); int c = 0; %s { %s { void* w = fn_00b5b3b0(a, k->ix); c++; %s p++; } } %s }'%(l,cc,q.replace('k + 9','k->id + 9'),(e%0).replace('+ 0','+ c * 32')))
C('00b02894','P1HPvS1_j',*P)
if __name__=='__main__': main()
