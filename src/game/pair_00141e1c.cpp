#include "wkc2.h"
struct E { u32 a, b, c, n; }; struct S { char p[16]; E e[6]; }; extern "C" static void __attribute__((noinline)) stub_00141c3c(S* p0, u32 p1, u32 p2, u32 p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }
extern "C" static void __attribute__((noinline)) stub_00140ec0(S* p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" void fn_00141e1c(S* s) { E* end = s->e + 6; for (E* e = s->e; end > e; e++) { if (!e->b && !e->a) continue; if (++e->n > 20) { stub_00141c3c(s, e->a, e->b, e->c, 1); stub_00140ec0(s, e->a, e->b); } } }
}
