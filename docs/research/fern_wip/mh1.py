from mab import *; F.clear()
from mam import main
import itertools as it
VV='typedef __attribute__((altivec(vector__))) float V4; struct V { u32 x, y, z, w; }; struct Vf { float x, y, z, w; };\n'
X=VV+'extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\nstruct O; struct H; union U { u32 v; int i; struct { short c, d; } s; float f; void* p; };\nstruct Hd { short a, b; U u; };\nextern "C" void* fn_00c62684(H*, u32); extern "C" void* fn_00b32654(O*, u32); extern "C" u32 fn_00b63210(void*, void*); extern "C" int fn_00b63268(void*, u32, int*); extern "C" V* fn_00b5b494(void*, void*); extern "C" V* fn_00b5b4bc(void*, void*);\nstruct O { int x[3]; int cur; int y; int beg; bool b; }; struct H { O* o; };\n'
EN=('O* o = h->o; o->cur = o->beg + %d; o->b = false;','O* o = h->o; o->b = false; o->cur = o->beg + %d;')
def perms(fl,n=60):
    import random; random.seed(3); L=list(it.permutations(fl)); random.shuffle(L); return [list(fl),list(fl)[::-1]]+L[:n]
hd=lambda k,s:['p->a = %d; p->b = %d;'%(k,s),'p->b = %d; p->a = %d;'%(s,k)]
P=[]
for e in EN:
 for h in hd(20,0):
  for o in it.permutations(('p->u.s.c = 0;','p->u.s.d = m & ~15;','p->e = id;','p->p = d;')):
   for q in (h+' '+' '.join(o),' '.join(o)+' '+h):
    P.append(X+'struct Pk : Hd { int e; void* p; };\nvoid f(H* h, int id, void* s, int n) { u32 m = n * 4; Pk* p = (Pk*)fn_00c62684(h, 16); void* d = fn_00b32654(h->o, m); fn_00bc8580(d, s, m); %s %s }'%(q,e%16))
C('00b02fd8','P1HiPvi',*P)
P=[]
for e in EN:
 for h in hd(14,16):
  for q in ('p->u.v = 0; '+h,h+' p->u.v = 0;'):
   for vt in ('V','Vf'):
    for c in ('p->v = *(%s*)v;'%vt,'%s* w = (%s*)v; p->v.x = w->x; p->v.y = w->y; p->v.z = w->z; p->v.w = w->w;'%(vt,vt)):
     P.append(X+'struct Pk : Hd { int d[2]; %s v; };\nvoid f(H* h, void* a, void* b) { Pk* p = (Pk*)fn_00c62684(h, 32); V* v = fn_00b5b494(a, b); %s %s %s }'%(vt,q,c,e%32))
C('00b02c68','P1HPvS1_',*P)
C('00b02ba4','P1HiPvS1_',*[s.split('\n',1)[1].replace('__PLACE','') for s in []])
P2=[]
for s in P:
  s2=s.replace('int d[2]; ','int e; int d; ').replace('void f(H* h, void*','void f(H* h, int id, void*').replace('v = fn_00b5b494','v = fn_00b5b4bc').replace('p->a = 14;','p->a = 15;')
  P2+=[s2.replace('p->u.v = 0;','p->u.v = 0; p->e = id;'),s2.replace('p->u.v = 0;','p->e = id; p->u.v = 0;')]
F['00b02ba4']=[]; C('00b02ba4','P1HiPvS1_',*P2)
P=[]
for e in EN:
 for h in hd(25,16):
  for o in it.permutations(('p->u.s.c = 0; p->u.s.d = 0;','p->e = id + 9;','p->v = *(V4*)d;')):
   for c in ('*d = *s;',):
    for q in (h+' '+' '.join(o),' '.join(o)+' '+h):
     P.append(X+'struct Pk : Hd { int e; int z; V4 v; };\nvoid f(H* h, int id, V* s) { V* d = (V*)fn_00b32654(h->o, 16); *d = *s; Pk* p = (Pk*)fn_00c62684(h, 32); %s %s }'%(q,e%32))
for a in ('00b027c4','00b03420'): C(a,'P1HiP1V',*P)
P=[]
for e in EN:
 for h in hd(13,16):
  for o in it.permutations(('p->u.s.c = 32;','p->u.s.d = 0;','p->e = r;','p->g = n + z;')):
   for q in (h+' '+' '.join(o)+' p->h = id;',' '.join(o)+' p->h = id; '+h):
     P.append(X+'struct Pk : Hd { int e; int g; int h; };\nvoid f(H* h, int id, void* s, int n, void* k) { Pk* p = (Pk*)fn_00c62684(h, 32); int z; int r = fn_00b63268(s, fn_00b63210(s, k), &z); %s %s }'%(q,e%32))
C('00b02a2c','P1HiPviS1_',*P)
if __name__=='__main__': main()
