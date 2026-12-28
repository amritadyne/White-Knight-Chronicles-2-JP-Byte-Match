#include "wkc2.h"
struct GG { char p[1348]; u32 t[192]; }; static GG g_005636e8_0; extern "C" void* stub_g005636e8() { return &g_005636e8_0; } extern "C" { void fn_00bc2f30(void*, int, u32); int fn_0059a0f4(u32*); u32 fn_0059a1c4(u32*); } extern "C" static void* __attribute__((noinline)) stub_00562e6c(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static int __attribute__((noinline)) stub_005604ec(void* p0, u16 p1, u32* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" signed char fn_005636e8(void* s, u16 a, int k) { void* h = stub_00562e6c(s, 0); fn_00bc2f30(g_005636e8_0.t, 0, 768); int n = stub_005604ec(h, a, g_005636e8_0.t); int r = 0; u32* p = g_005636e8_0.t; if (n == 0) return 0; for (int i = 0; i != n; i++, p++) if (fn_0059a0f4(p) == k) r |= fn_0059a1c4(p); return r; }
}
