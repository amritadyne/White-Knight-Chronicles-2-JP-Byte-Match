#include "wkc2.h"
extern "C" { extern char g_00435d84_0[]; u32 fn_000769b4(void*, u32, int, int, int, int); } extern "C" static int __attribute__((noinline)) stub_004357a0(u32 p0, u32 p1, u32 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" int fn_00435d84(u32 s, int a, int b) { if ((a == 0) | (b == 0)) return 0; u32 x = fn_000769b4(g_00435d84_0, a, 0, -1, 0, 0); u32 y = fn_000769b4(g_00435d84_0, b, 0, -1, 0, 0); return stub_004357a0(s, x, y); }
}
