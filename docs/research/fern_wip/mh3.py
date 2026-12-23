from mab import *; F.clear()
from mam import main
import itertools as it
B0='extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\nstruct O; struct H; union V { struct { u32 x, y, z, w; }; float f[4]; u32 u[4]; };\ntypedef __attribute__((altivec(vector__))) float V4;\nstruct Hd { short a, b; union { struct { u32 v; int e; int d; } i; struct { short c, d; int e; int g; } s; } u; };\nextern "C" void* fn_00c62684(H*, u32); extern "C" void* fn_00b32654(O*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V* fn_00b5b494(void*, void*); extern "C" V* fn_00b5b4bc(void*, void*);\nstruct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };\n'
X=B0
EN=('O* o = h->o; o->cur = o->beg + %d; o->b = false;','O* o = h->o; o->b = false; o->cur = o->beg + %d;')
hd=lambda k,s:['p->a = %d; p->b = %d;'%(k,s),'p->b = %d; p->a = %d;'%(s,k)]
for a,fn,k,ex,sg in (('00b02c68','fn_00b5b494',14,'','P1HPvS1_'),('00b02ba4','fn_00b5b4bc',15,'int id, ','P1HiPvS1_')):
 P=[]
 for e in EN:
  for h in hd(k,16):
   for ie in (['p->u.i.v = 0;'] if k==14 else ['p->u.i.e = id; p->u.i.v = 0;','p->u.i.v = 0; p->u.i.e = id;']):
    for q in (ie+' '+h,h+' '+ie):
     for vt,cs in (('V v;',('p->v = *v;','p->v.x = v->x; p->v.y = v->y; p->v.z = v->z; p->v.w = v->w;','for (int i = 0; i < 4; i++) p->v.u[i] = v->u[i];')),('u32 v[4];',('p->v[0] = v->x; p->v[1] = v->y; p->v[2] = v->z; p->v[3] = v->w;','for (int i = 0; i < 4; i++) p->v[i] = v->u[i];'))):
      for c in cs: P.append(X+'struct Pk : Hd { %s };\nvoid f(H* h, %svoid* a, void* b) { Pk* p = (Pk*)fn_00c62684(h, 32); V* v = %s(a, b); %s %s %s }'%(vt,ex,fn,q,c,e%32))
 C(a,sg,*P)
P=[]
for e in EN:
 for h in hd(25,16):
  for o in it.permutations(('p->u.s.c = 0; p->u.s.d = 0;','p->u.s.e = id + 9;','p->v = *(V4*)d;')):
   for c in ('*d = *s;','d->x = s->x; d->y = s->y; d->z = s->z; d->w = s->w;'):
    for q in (h+' '+' '.join(o),' '.join(o)+' '+h):
     P.append(X+'struct Pk : Hd { V4 v; };\nvoid f(H* h, int id, V* s) { V* d = (V*)fn_00b32654(h->o, 16); %s Pk* p = (Pk*)fn_00c62684(h, 32); %s %s }'%(c,q,e%32))
for a in ('00b027c4','00b03420'): C(a,'P1HiP1V',*P)
P=[]
for e in EN:
 for h in hd(13,16):
  for o in it.permutations(('p->u.s.c = 32;','p->u.s.d = 0;','p->u.s.e = r;','p->u.s.g = n;')):
   for q in (h+' '+' '.join(o)+' p->h = id;',' '.join(o)+' p->h = id; '+h):
     P.append(X+'struct Pk : Hd { int h; };\nvoid f(H* h, int id, void* s, int n, void* k) { Pk* p = (Pk*)fn_00c62684(h, 32); int z; int r = fn_00b63268(s, fn_00b63210(s, k), &z); n += z; %s %s }'%(q,e%32))
C('00b02a2c','P1HiPviS1_',*P)
if __name__=='__main__': main()
