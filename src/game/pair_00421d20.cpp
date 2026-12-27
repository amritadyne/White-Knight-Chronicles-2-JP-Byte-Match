#include "wkc2.h"
#include "wkc2.h"
struct E { int a, b; int c; }; struct P { P() {} u32 a, b; u32 z[2]; }; struct S { S() {} long a, b; int c; int z; long b1; int c1; int z1[2]; long b2; int c2; int z2[5]; int k; };
extern "C" int fn_00421d20(S* s) { E t[5] = { { 0 }, { s->a, s->b, s->c }, { s->a, s->b1, s->c1 }, { s->a, s->b2, s->c2 } }; E* e = &t[s->k]; bool r; if (!e->a) return 0; if (!e->b) return 0; r = e->c == 0; return !r;}
