#include "wkc2.h"
struct S { char p[8]; u32 a, b, c; u32 d, e; u16 f; }; extern "C" static void __attribute__((noinline)) stub_009944e8(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" { struct GG { u32 n; u32 z; void* t[1024]; } g_00996574_0; struct E { int id; void* f; }; extern E g_00996574_1[]; void fn_00994f4c(); }
extern "C" {
extern "C" void fn_00996574(S* s) { s->a = 0; s->b = 0; s->c = 0; s->f = 0;stub_009944e8(s); for (int i = 0; i < 1024; i++) g_00996574_0.t[i] = 0; void* f = (void*)fn_00994f4c; const E* e = &g_00996574_1[0];do { g_00996574_0.t[e->id] = f; f = e->f;e++; } while (f); g_00996574_0.n = 0; }
}
