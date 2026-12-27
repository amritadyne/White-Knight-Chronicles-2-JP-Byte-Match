#include "wkc2.h"
extern "C" void stub_any();
static inline u32 al(u32 x) { return (x + 15) & ~15; }
extern "C" { void fn_00bce070(void*); u32 fn_00b5da5c(void*, void*); u32 fn_00b5df7c(void*, void*, u32, void*, u32*); }
static inline u32 a2(u32 x, u32 a) { return (x + a - 1) & ~(a - 1); }
u32 f(void* o) { u8 a; u32 x[25]; u32 n; u32 y[32][2]; fn_00bce070(o); u32 s = al(fn_00b5da5c(o, &a) + 80); n = 32; u32 k = fn_00b5df7c(o, x, 25, y, &n); s += al(n * 16 + al(n * 2) + 32 + k * 4); return al(s); }
// as ._Z1fPv 00b5eab8
