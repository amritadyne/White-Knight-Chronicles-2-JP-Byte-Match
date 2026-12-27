#include "wkc2.h"
#include "wkc2.h"
struct Gg { char z[112]; void* m; }; extern Gg* g_014a54b8; struct S { char p0[4280]; int k; char p1[93]; u8 a; char p2[42]; int b; };
extern "C" { static int __attribute__((noinline)) stub_008e1964(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_008dec1c(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_008decac(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void fn_00bc8a60(S*); void fn_00bc8ff0(void*, int); }
extern "C" int fn_008e1bd8(S* s) { fn_00bc8a60(s); if (s->k == 1) stub_008e1964(s, 1); if (s->a != 0) { s->a = 0; stub_008dec1c(s); __typeof__(g_014a54b8->m) x_0 = g_014a54b8->m; void* m = x_0; if (m) fn_00bc8ff0(m, 4);} if (s->b == 1) stub_008decac(s); return 0; }
