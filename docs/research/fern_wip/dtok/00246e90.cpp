extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
struct N { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a83c(void*, void*, N**, N**, X*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_0023f0b0(void*, N*, N*, X*, void*, float, int) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_002468d8(void*, N*, N*, X*, u8, u8) { stub_any(); return 0; }
extern "C" int fn_00246e90(void* a, u8 b, u8 c, void* d, float f) { int r = 0; void* p = g_p; if (p) { N* m = 0; N* n = 0; X x; if (stub_0023a83c(p, a, &m, &n, &x)) { int a1 = stub_0023f0b0(p, m, n, &x, d, f, 1); int b1 = stub_002468d8(p, m, n, &x, b, c); r = (a1 & b1) != 0; } } return r; }
// as .fn_00246e90 00246e90
