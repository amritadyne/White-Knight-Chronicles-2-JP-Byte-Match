extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_0023f668 { char p[12]; X_0023f668() __asm__("fn_00556538"); X_0023f668(const X_0023f668&); ~X_0023f668() __asm__("fn_00556554"); };
struct N_0023f668 { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a83c(void*, void*, N_0023f668**, N_0023f668**, X_0023f668*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_0023f0b0(void*, N_0023f668*, N_0023f668*, X_0023f668*, void*, float, int) { stub_any(); return 0; }
extern "C" int fn_0023f668(void* a, void* b, float c) { void* p = g_p; if (p) { N_0023f668* m = 0; N_0023f668* n = 0; X_0023f668 x; stub_0023a83c(p, a, &m, &n, &x); return stub_0023f0b0(p, m, n, &x, b, c, 1); } return 0; }
// as .fn_0023f668 0023f668
