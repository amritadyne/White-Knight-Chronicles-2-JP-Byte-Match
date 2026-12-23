extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_00247120 { char p[12]; X_00247120() __asm__("fn_00556538"); X_00247120(const X_00247120&); ~X_00247120() __asm__("fn_00556554"); };
struct N_00247120 { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a83c(void*, void*, N_00247120**, N_00247120**, X_00247120*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_002468d8(void*, N_00247120*, N_00247120*, X_00247120*, u8, u8) { stub_any(); return 0; }
extern "C" int fn_00247120(void* a, u8 b, u8 c) { int r = 0; void* p = g_p; if (p) { N_00247120* m = 0; N_00247120* n = 0; X_00247120 x; if (stub_0023a83c(p, a, &m, &n, &x)) r = stub_002468d8(p, m, n, &x, b, c); } return r; }
// as .fn_00247120 00247120
