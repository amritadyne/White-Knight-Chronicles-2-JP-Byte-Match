#include "wkc2.h"
struct S { char p[10204]; int a, b; }; struct Gb { char p[120]; void* m; }; extern "C" { extern Gb* g_008fbb68_0; extern u32 g_008fbb68_1; void fn_00bc80c0(void*, u32); } extern "C" static void __attribute__((noinline)) stub_008f884c(S* p0, int p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_008f87e4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static int __attribute__((noinline)) stub_008f5634(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_008fbb68(S* s, int k, void* c) { int a = s->a; int r = a; if (a == -1) r = stub_008f5634(s); bool f = a == -1; if (r != s->b) { if (r == -1) { if (s->b != -1) stub_008f87e4(s); } else { if (f) fn_00bc80c0(g_008fbb68_0->m, g_008fbb68_1); stub_008f884c(s, k, c); } } s->b = r; }
}
