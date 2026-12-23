extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
struct N { char p[16]; u64 f : 18, g : 1, h : 45; };
extern void* g_p;
extern "C" u8 __attribute__((noinline)) stub_0023a980(void*, u32, N**, X*) { stub_any(); return 0; }
extern "C" u8 __attribute__((noinline)) stub_002468d8(void*, void*, N*, X*, u8, u8) { stub_any(); return 0; }
struct T { int a; u32 b; };
extern "C" int fn_00246fdc(T* t, u8 b, u8 c) { if (t) { void* p = g_p; if (p) { N* n = 0; X x; int r = 0; if (stub_0023a980(p, t->b, &n, &x)) r = stub_002468d8(p, t, n, &x, b, c); return r; } } return 0; }
// as .fn_00246fdc 00246fdc
