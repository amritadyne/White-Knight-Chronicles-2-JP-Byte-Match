#include "wkc2.h"
#include "wkc2.h"
struct P2 { int a, b; }; struct O5 { virtual void v0(); virtual void vv(); virtual void v1(P2*); }; struct E { char z[8]; int k; u8 z1; u8 on; u16 z2; int z3[8]; }; struct T9 { int id[8]; char z[32]; struct { int z[2]; int k; u8 z1; u8 on; u16 z2; int zz[8]; } e[7]; char z4[16]; u8 bits; }; struct S { char z[16]; O5* o; int z1; T9* t; };
static inline void clr(u8* b, int k) { *b &= ~(1 << (u8)(7 - k)); }
extern "C" void fn_0002a4c0(S* s, int k) { T9* t = s->t; if (t->e[k].on == 1) { O5* o = s->o; if (o) { P2 p; p.b = t->e[k].k; p.a = t->id[k]; o->v1(&p); t = s->t; } } clr(&t->bits, k); }
