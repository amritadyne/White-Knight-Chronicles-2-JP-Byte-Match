#include "wkc2.h"
extern "C" { extern const char g_006ccfc4_0[], g_006ccfc4_1[], g_006ccfc4_2[], g_006ccfc4_3[], g_006ccfc4_4[], g_006ccfc4_5[]; u32 fn_000769b4(const char*, const char*, int, int, int, int); } extern "C" static void __attribute__((noinline)) stub_006ae4f0(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

extern "C" {
extern "C" void fn_006ccfc4(void* s, u16 k) { u32 l[5] = { fn_000769b4(g_006ccfc4_0, g_006ccfc4_1, 0, -1, 0, 0), fn_000769b4(g_006ccfc4_0, g_006ccfc4_2, 0, -1, 0, 0), fn_000769b4(g_006ccfc4_0, g_006ccfc4_3, 0, -1, 0, 0), fn_000769b4(g_006ccfc4_0, g_006ccfc4_4, 0, -1, 0, 0), fn_000769b4(g_006ccfc4_0, g_006ccfc4_5, 0, -1, 0, 0) }; stub_006ae4f0(s, l[(u16)k]); }
}
