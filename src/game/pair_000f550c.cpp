#include "wkc2.h"
#include "wkc2.h"
struct E { u32 b : 1; u32 z : 31; int a; float c; char x[28]; int k; int z1; }; struct S { char z[6636]; E e[128]; }; extern "C" void fn_0013ba5c(void*);
extern "C" void fn_000f550c(S* s, int k) { for (int i = 0; i < 128; i++) if (s->e[i].k == k) { fn_0013ba5c(s->e[i].x); s->e[i].a = 0; s->e[i].c = 0; s->e[i].b = 0; } }
