#include "wkc2.h"
struct Tb { int a, b; }; struct Ts { int on; Tb* p; int n; }; extern "C" { extern Tb g_013548dc_[]; extern Ts g_0153abc4_; int fn_00aa8158(const void*, const void*); Tb* fn_00aa6780(int, int); void fn_00bc9690(void*, u32, u32, int (*)(const void*, const void*)); void fn_00aa8188(); }
int f() { g_0153abc4_.on = 1; g_0153abc4_.p = 0; g_0153abc4_.n = 0; while (g_013548dc_[g_0153abc4_.n].a) g_0153abc4_.n++; Tb* d = g_0153abc4_.p = fn_00aa6780(g_0153abc4_.n * 8, 1); if (!g_0153abc4_.p) { fn_00aa8188(); return 0; } for (int i = 0; g_013548dc_[i].a; i++) { g_0153abc4_.p[i].a = g_013548dc_[i].a; g_0153abc4_.p[i].b = g_013548dc_[i].b; } fn_00bc9690(g_0153abc4_.p, g_0153abc4_.n, 8, fn_00aa8158); return 1; }
// as ._Z1fv 00aa81d8
