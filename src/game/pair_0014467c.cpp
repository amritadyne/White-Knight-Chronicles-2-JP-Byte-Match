#include "wkc2.h"
struct M { u8 a, b; u16 z; u32 k; }; struct G { char p[128]; void* h; }; extern "C" { extern G* g_0014467c_0; void* fn_0054bb50(); u8 fn_00562e00(void*); int fn_0054d84c(u8); u8 fn_000fde80(void*, int, int, int, M*, int, int); }
extern "C" {
extern "C" int fn_0014467c(u8 a, u32 k) { void* p = fn_0054bb50(); if (!p) return 0; void* h = g_0014467c_0->h; M m = {0}; m.a = 2; m.b = a; m.k = k; return fn_000fde80(h, 0, 4354, 8, &m, 2, fn_0054d84c(fn_00562e00(p))); }
}
