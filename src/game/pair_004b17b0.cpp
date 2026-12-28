#include "wkc2.h"
struct E { u32 z[3]; u32 a; u32 b; u32 y[3]; }; struct S { u32 z; u32 e; u32 y; u32 n; }; struct C1 { u32 z[2]; void* o; }; struct B { u32 z[2]; C1* c; }; struct G { char p[108]; B* b; }; extern "C" { extern G* g_004b17b0_0; u32 fn_000331dc(void*, u32, int); u32 fn_00033138(void*, u32, int); }
extern "C" {
extern "C" int fn_004b17b0(S* s) { u32 t = s->e; void* o = g_004b17b0_0->b->c->o; for (u32 i = 0; i < s->n; i++) { E* e = (E*)(t + i * 32); e->a = fn_000331dc(o, e->a, 1); e->b = fn_00033138(o, e->b, 1); } return 1; }
}
