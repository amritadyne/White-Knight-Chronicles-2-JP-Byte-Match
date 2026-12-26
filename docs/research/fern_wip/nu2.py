import re,itertools,os; from ng5 import *
from np7 import sc
from par import par
F.clear()
ASS=[l for l in open(os.environ['S']+'/hkok/00b7b0e8.cpp') if l.startswith('#define ASS')][0]
z='#include "wkc2.h"\n'+SA+sc(1)+'''extern "C" { void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6b7a8(void*); int fn_0105af08(void*, u64); int fn_0105af28(void*); }
extern char co[] __asm__("lbl_01552ac0");
'''+ASS+'''struct Pl { u32 z[73]; };
struct Gt { u32 z0[20]; Pl p80, p372; char z1[2269-664]; bool b2269; }; Gt g __asm__("lbl_01551208");
struct Ct; extern Ct* gc __asm__("lbl_015502b0");
struct X { u32* p; u32 v; };
struct C { char z[28]; u32 w28; u32 z32[2]; u32 w40, w44, w48; bool b52, b53, b54; char z55[448-55]; X* a448[2]; int i456; X* a460[2]; int i468; char z472[816-472]; u32 m[6]; };
extern "C" { void fn_00b7c5fc(C*); u32* fn_0105ad88(u32); void fn_00bce240(Ct*); void fn_00bce120(Ct*, u8, u32); void fn_00bce250(Ct*, u8, u32); void fn_00bce260(Ct*, u8); void fn_00ae33f8(Ct*); void fn_00bce100(Ct*, u8); void fn_00bce230(Ct*, u32); void fn_00b8a050(Pl*, u32); void fn_00b898f4(Pl*); void fn_00bcdf70(Ct*, u8, u32); int fn_0105ab48(Ct*, u8); }
'''
AS='if (!c->b53) { ASS("e", "d:/project", 1406); for (;;) {} } '
P1='fn_00bce100(gc, (c->w40 & 1) ? 3 : 1); fn_00bce230(gc, 0); if (g.b2269) { u8 l = c->w28 + 66; fn_00bce120(gc, l, 0); fn_00bce250(gc, l, 1); } fn_00b7c5fc(c); '
WA='if (c->b54) for (;;) { u32* r = fn_0105ad88(68); if (!(c->w40 > *r)) break; sc1(30, 141); } '
P2='c->w40++; c->b54 = 1; fn_00ae33f8(gc); fn_00b8a050(&g.p80, 0); fn_00b898f4(&g.p80); fn_00b8a050(&g.p372, 0); fn_00b898f4(&g.p372); '
P3=['c->i456 = (c->i456 + 1) & 1; X* x = c->a448[c->i456]; x->v = *x->p; c->i468 = (c->i468 + 1) & 1; X* y = c->a460[c->i468]; y->v = *y->p; ','c->i456 = (c->i456 + 1) % 2; c->a448[c->i456]->v = *c->a448[c->i456]->p; c->i468 = (c->i468 + 1) % 2; c->a460[c->i468]->v = *c->a460[c->i468]->p; ']
P4='fn_00bcdf70(gc, 68, c->w40); if (!g.b2269) { fn_00bce240(gc); fn_00bce260(gc, c->w28); fn_00ae33f8(gc); } else { int q; while ((q = fn_0105ab48(gc, c->w28)) == (int)0x802100ff) sc1(30, 141); fn_00bcdf70(gc, 65, (c->w28 << 8) | q); fn_00ae33f8(gc); } c->w28 = (c->w28 + 1) & 1; '
P4b=P4.replace('if (!g.b2269) {','if (g.b2269) {').replace('fn_00bce240(gc); fn_00bce260(gc, c->w28); fn_00ae33f8(gc); } else { int q;','int q;').replace('fn_00ae33f8(gc); } c->w28','fn_00ae33f8(gc); } else { fn_00bce240(gc); fn_00bce260(gc, c->w28); fn_00ae33f8(gc); } c->w28')
if __name__!='__main__' or 1:
 for p3 in P3:
  for p4 in (P4,P4b):
   for it in ('int','u32'):
    for ar in ('bool a','int a'):
     zz=z if it=='int' else z.replace('int i456','u32 i456').replace('int i468','u32 i468')
     C('00b7db6c','P1C'+ar[0],zz+'void f(C* c, %s) { fn_0105af08(c->m, 0); %sif (a) { %s%s%s%s%s} c->b53 = 0; fn_0105af28(c->m); }'%(ar,AS,P1,WA,P2,p3,p4))
if __name__=='__main__': par('00b7db6c',F['00b7db6c'],90)
