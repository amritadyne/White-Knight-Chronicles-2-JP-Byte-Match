#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[36]; u32 z : 1; bool f : 1; u32 y : 30; char q[84]; u32 a[2]; };
extern "C" const u16 g_011b72d8[2]; extern "C" void fn_00053060(void*, void*, u32); 
extern "C" void fn_006368c8(S* s, E* e) { if (!e) return; void* r = e->r; if (s->f) { for (int i = 1; i >= 0; i--) { if (s->a[i]) { for (int j = g_011b72d8[i] - 1; j >= 0; j--) fn_00053060(e, r, s->a[i] + j); s->a[i] = 0; } } s->f = false; } }
