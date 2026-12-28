#include "wkc2.h"
struct M { vector float r[3]; }; struct T1 { u32 n; u32 z[3]; M m[1]; }; struct S { u32 z; T1* t; }; extern "C" static void __attribute__((noinline)) stub_003d30ac(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_003d36b8(S* s) { M* p = s->t->m; M* e = p + s->t->n; for (; p < e; p++) if (((u32*)p)[2]) { vector float z = (vector float)vec_splat_u32(0); p->r[0] = z; p->r[1] = z; p->r[2] = z; s->t->n--; } stub_003d30ac(s); }
}
