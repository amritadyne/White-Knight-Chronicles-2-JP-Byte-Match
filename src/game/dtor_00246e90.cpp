extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_00246e90 { char p[12]; X_00246e90() __asm__("fn_00556538"); X_00246e90(const X_00246e90&); ~X_00246e90() __asm__("fn_00556554"); };
struct N_00246e90 { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a83c(void*, void*, N_00246e90**, N_00246e90**, X_00246e90*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_0023f0b0(void*, N_00246e90*, N_00246e90*, X_00246e90*, void*, float, int) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_002468d8(void*, N_00246e90*, N_00246e90*, X_00246e90*, u8, u8) { stub_any(); return 0; }
extern "C" int fn_00246e90(void* a, u8 b, u8 c, void* d, float f) { int r = 0; void* p = g_p; if (p) { N_00246e90* m = 0; N_00246e90* n = 0; X_00246e90 x; if (stub_0023a83c(p, a, &m, &n, &x)) { int a1 = stub_0023f0b0(p, m, n, &x, d, f, 1); int b1 = stub_002468d8(p, m, n, &x, b, c); r = (a1 & b1) != 0; } } return r; }
// as .fn_00246e90 00246e90
