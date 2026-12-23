extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
struct N { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a83c(void*, void*, N**, N**, X*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_0023f0b0(void*, N*, N*, X*, void*, float, int) { stub_any(); return 0; }
extern "C" int fn_0023f668(void* a, void* b, float c) { void* p = g_p; if (p) { N* m = 0; N* n = 0; X x; stub_0023a83c(p, a, &m, &n, &x); return stub_0023f0b0(p, m, n, &x, b, c, 1); } return 0; }
// as .fn_0023f668 0023f668
