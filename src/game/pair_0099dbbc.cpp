#include "wkc2.h"
struct E { u32 a, b; }; struct R { u32 h; int n; u32 z; E* e; }; struct S { char p[68]; void* h; }; extern "C" int fn_00bcd390(void*, void*, int); extern "C" static void __attribute__((noinline)) stub_0099ce2c(E* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0099ce74(R* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" int fn_0099dbbc(S* s, R* t) { if (!t) return 0; void* h = s->h; E* e = t->e; int n = t->n; if (e && n) for (int i = 0; i != n; i++, e++) stub_0099ce2c(e); if (t->h) fn_00bcd390(h, (void*)t->h, 0); fn_00bcd390(h, t->e, 0); stub_0099ce74(t); return 1; }
}
