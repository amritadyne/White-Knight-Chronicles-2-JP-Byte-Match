#include "wkc2.h"
struct E { char p[404]; void* r; }; struct A { char z[8]; u32 a[23]; u32 f : 1; u32 y : 31; }; struct S { char p[112]; A a; }; extern "C" const u16 g_011bb118[12]; extern "C" void fn_00bc89e0(void*, void*, u32);
extern "C" void fn_0088da84(S* s, E* e) { if (!e) return; void* r = e->r; if (s->a.f) { for (int i = 11; i >= 0; i--) { if (s->a.a[i]) { for (int j = 0; j < g_011bb118[i]; j++) fn_00bc89e0(e, r, s->a.a[i] + j); } } s->a.f = 0; } }
