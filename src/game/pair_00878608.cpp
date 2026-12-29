#include "wkc2.h"
struct S { char p[124]; int a; u32 y; union { int k; char k__[4]; }; }; struct W { char p[404]; u32 id; }; extern "C" void fn_00bc8110(W*, u32, u32, int, int); extern "C" { int fn_00878608(S* s, int k, W* w) { u32 id = w->id; u64 kk374 = w->id; if (s->k < 0) fn_00bc8110(w, w->id, s->a, 1, 0); fn_00bc8110(w, kk374, 539, 1, 0); return 1; } } 
