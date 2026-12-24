from mab import *; F.clear()
import mh3, mh6, mh7; F.clear()
from mam import main
import itertools as it
X=mh3.X; EN=mh3.EN; XU=mh6.XU
# 02894 : mask loop
P=[]
for e in EN:
 for q in ('p->v.v = *(V4*)w; p->u.s.e = id + 9; p->u.s.d = 0; p->u.s.c = 0; p->b = 16; p->a = 25;','p->a = 25; p->b = 16; p->u.s.c = 0; p->u.s.d = 0; p->u.s.e = id + 9; p->v.v = *(V4*)w;'):
  for l in ('for (u32 i = 0; i < t->n; i++, k++)',):
   for cc in ('int id = k->id; if (mask & (1 << id)) continue;',):
    for pp in ('p++;',):
     for al in ('(u16)(t->n * 32)','t->n * 32'):
      P.append(XU+'struct Pk : Hd { UV v; };\nstruct K { u16 id, ix; }; struct Tb { int x[3]; u16 n; };\nextern "C" Tb* fn_00b5b350(void*, void*); extern "C" K* fn_00b5b394(void*, Tb*); extern "C" void* fn_00b5b3b0(void*, u16);\nvoid f(H* h, void* a, void* b, u32 mask) { Tb* t = fn_00b5b350(a, b); K* k = fn_00b5b394(a, t); Pk* p = (Pk*)fn_00c62684(h, %s); int c = 0; %s { %s c++; void* w = fn_00b5b3b0(a, k->ix); %s %s } %s }'%(al,l,cc,q,pp,(e%0).replace('+ 0','+ c * 32')))
C('00b02894','P1HPvS1_j',*P)
# 01bf4/01cbc with union values
HH='struct Ro { int x[3]; int cur; int y; int beg; bool b; char z[48]; void* p; }; struct Hr { int id; }; union Qu { struct { int a, b, c, d; } s; }; struct Qs { int a, b, c, d; };\nextern "C" Ro* fn_00b3d44c(void*, u8); extern "C" void* fn_00b3d670(void*); extern "C" void* fn_00b32654(void*, u32); extern "C" void fn_00b00ec4(void*, void*); extern "C" Qs* fn_00b3258c(Ro*, u32);\nextern void* gm __asm__("lbl_01550418"); extern void* gc __asm__("lbl_01550c04");\n'
for hd in ('struct Hd { Ro* r; int id; Qs* q; %s };\n',):
 for rn in ('%s','struct X_ { %s };'):
  pass
P1=[];P2=[]
for e in EN:
 e=(e%16).replace('O* o = h->o;','Ro* o = h->r;')
 for z in ('q->d = 0; q->c = 0; q->b = 0; q->a = 1;','q->a = 1; q->b = 0; q->c = 0; q->d = 0;'):
  for st in ('h->r = r; h->id = *(int*)r;','int i = *(int*)r; h->r = r; h->id = i;'):
   for w in (0,1):
    body='%s %s Qs* q = fn_00b3258c(h->r, 16); %s h->q = q; %s'
    inn='al(r); fn_00b00ec4(h->r->p, gc);' if w else 'r->p = fn_00b32654(r, 528); fn_00b00ec4(h->r->p, gc);'
    pre=HH+hd.replace('%s','')+('static inline void al(Ro* r) { r->p = fn_00b32654(r, 528); }\n' if w else '')
    P1.append(pre+'void f(Hd* h) { fn_00b3d670(gm); Ro* r = fn_00b3d44c(gm, 1); %s }'%(body%(st,inn,z,e)))
    P2.append(pre+'void f(Hd* h, bool b) { Ro* r = fn_00b3d44c(gm, b); %s }'%(body%(st,'if (b) { '+inn+' }',z,e)))
C('00b01cbc','P2Hd',*P1); C('00b01bf4','P2Hdb',*P2)
if __name__=='__main__': main()
