#include "wkc2.h"
#include "wkc2.h"
struct E { u32 k; u16 h; char z[42]; }; struct F { u32 k; int z[2]; u16 z1; u16 c; u16 h; u16 d; int z2; }; struct T { u32 n; int z[3]; E e[128]; u32 m; int z1; F f[384]; u32 q; int z3; char g[20480]; }; struct B { int a; u16 h; }; struct S { int z; T* t; B* b; };
extern "C" void* fn_00bc2f30(void*, int, u32);
extern "C" void fn_003d3734(S* s, int f) { if (s->t) { fn_00bc2f30(s->t->e, 0, 6144); fn_00bc2f30(s->t->g, 0, 20480); s->t->n = 0; s->t->q = 0; if (f) { fn_00bc2f30(s->t->f, 0, 9216); s->t->m = 0; } } if (s->b) s->b->a = 0; }
