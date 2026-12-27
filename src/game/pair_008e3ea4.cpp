#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[192]; u32 a[2]; char q[56]; u32 f : 1; u32 y : 31; }; extern "C" const u16 g_011bb4d8[2]; extern "C" void fn_00bc89e0(void*, void*, u32); 
extern "C" void fn_008e3ea4(S* s, E* e) { if (!e) return; void* r = e->r; if (s->f) { for (int i = 1; i >= 0; i--) { if (s->a[i]) { for (int j = g_011bb4d8[i] - 1; j >= 0; j--) fn_00bc89e0(e, r, s->a[i] + j); s->a[i] = 0; } } s->f = 0; } }
