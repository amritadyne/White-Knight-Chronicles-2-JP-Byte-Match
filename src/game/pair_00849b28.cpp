#include "wkc2.h"
struct E { char p[404]; void* r; }; struct T { int z; u32 a[5]; }; struct S { char p[208]; T t; char q[72]; u32 f : 1; u32 y : 31; }; extern "C" const u8 g_011bad80[5]; extern "C" void fn_00bc89e0(void*, void*, u32); 
extern "C" void fn_00849b28(S* s, E* e) { void* r = e->r; if (s->f) { for (int i = 4; i >= 0; i--) { if (s->t.a[i]) { for (int j = g_011bad80[i] - 1; j >= 0; j--) fn_00bc89e0(e, r, s->t.a[i] + j); s->t.a[i] = 0; } } s->f = 0; } }
