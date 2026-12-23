extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_00246fdc { char p[12]; X_00246fdc() __asm__("fn_00556538"); X_00246fdc(const X_00246fdc&); ~X_00246fdc() __asm__("fn_00556554"); };
struct N_00246fdc { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a980(void*, u32, N_00246fdc**, X_00246fdc*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_002468d8(void*, void*, N_00246fdc*, X_00246fdc*, u8, u8) { stub_any(); return 0; }
struct T_00246fdc { int a; u32 b; };
extern "C" int fn_00246fdc(T_00246fdc* t, u8 b, u8 c) { if (t) { void* p = g_p; if (p) { N_00246fdc* n = 0; X_00246fdc x; int r = 0; if (stub_0023a980(p, t->b, &n, &x)) r = stub_002468d8(p, t, n, &x, b, c); return r; } } return 0; }
// as .fn_00246fdc 00246fdc
