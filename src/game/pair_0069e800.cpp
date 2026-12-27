#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[4320]; int k; };
extern "C" void fn_000c03cc(S*);
extern "C" { static void __attribute__((noinline)) stub_0069e4a4(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" int fn_0069e800(S* s, int* p) { if (*p == 1) *p = 2; fn_000c03cc(s); if (s->k == 1) stub_0069e4a4(s, 1); return 0; }
