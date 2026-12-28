#include "wkc2.h"
struct E { u32 k; u32 z[6]; int a; }; struct S { u32 k; E* e; short n; }; extern "C" static void __attribute__((noinline)) stub_00993b18(E* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" E* fn_00993b40(S* s) { E* e = s->e; for (int i = 0; i < s->n; i++, e++) { if (e->a >= 0) { stub_00993b18(e); e->k = s->k; return e; } } return 0; }
}
