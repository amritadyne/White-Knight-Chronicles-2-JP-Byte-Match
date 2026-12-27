#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[140]; u32 a[4]; char q[1020]; u32 f : 1; u32 y : 31; }; extern "C" const u16 g_011bac18[4]; extern "C" void fn_00bc89e0(void*, void*, u32); 
extern "C" void fn_0083b870(S* s, E* e) { void* r = e->r; if (s->f) { for (int i = 3; i >= 0; i--) { if (s->a[i]) { for (int j = g_011bac18[i] - 1; j >= 0; j--) fn_00bc89e0(e, r, s->a[i] + j); s->a[i] = 0; } } s->f = 0; } }
