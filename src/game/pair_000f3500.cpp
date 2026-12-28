#include "wkc2.h"
extern "C" { void fn_00bc3490(void*, u32); extern struct GG { char p[132]; int n; u32 b; } g_000f3500_0; }
extern "C" {
extern "C" void fn_000f3500(int k, void* p, u64 n) { if (k > 12) __asm__ volatile("tw 31,1,1"); fn_00bc3490(p, n); if (p) { g_000f3500_0.n--; g_000f3500_0.b -= n; } }
}
