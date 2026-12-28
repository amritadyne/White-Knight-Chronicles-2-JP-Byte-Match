#include "wkc2.h"
enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

struct L1 { u32 a, b; void* f; u32 d; }; struct S { char p[11060]; ZE0_ k; }; struct A { u32 a, b; }; extern "C" { extern void* g_002c1cc4_0; void fn_002d1810(); void fn_002d186c(); void fn_00bc65b0(void*, L1*, int); }
extern "C" {
extern "C" void fn_002c1cc4(S* s, A* a) { L1 l; l.a = s->k; l.b = 0; l.d = 0; if (a->b) { l.f = (void*)fn_002d186c; fn_00bc65b0(g_002c1cc4_0, &l, 1); } if (a->a) { l.f = (void*)fn_002d1810; fn_00bc65b0(g_002c1cc4_0, &l, 1); } }
}
