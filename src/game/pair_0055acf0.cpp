#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00559934(void* a0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_005582d8(void* a0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0)); return r; } }
extern "C" { int fn_005604ec(void*, u16, void*); void* fn_00562e6c(u32, int); u32 fn_0059fb08(void*, u8, int); void fn_00bc2f30(void*, int, int); extern char g_01502c68[];
u32 fn_0055acf0(u32* a0, int a1) { void* t0 = fn_00562e6c(*a0, 0); fn_00bc2f30(g_01502c68 + 4, 0, 768); int n = fn_005604ec(t0, stub_00559934(a0), g_01502c68 + 4); void* p = g_01502c68 + 4; u32 s = 0; for (u32 i = 0; i < n; i++) { u32 t = fn_0059fb08(p, stub_005582d8(a0), a1); p = (char*)p + 4; s += t; } return s; } }
