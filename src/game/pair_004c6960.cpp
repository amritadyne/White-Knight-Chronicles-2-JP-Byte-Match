#include "wkc2.h"
#include "wkc2.h"
struct P { char z[29]; u8 on; }; struct E { u8 b; char z[7]; u32 v; int z1[2]; }; struct S { int z[3]; u32 v; P** p; E* e; u16 n; }; extern "C" void fn_004c937c(P*, u32);
extern "C" void fn_004c6960(S* s) { for (int i = 0; i < s->n; i++) { P* p = s->p[i]; if (p->on != 0) { E* e = &s->e[i]; if (!(e->b)) fn_004c937c(p, s->v); else fn_004c937c(p, e->v); } } }
