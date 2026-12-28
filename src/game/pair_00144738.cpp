#include "wkc2.h"
struct R { bool f; u32 v; R() {} }; extern "C" { void* fn_0054bb50(u32); int fn_00562e00(void*); int fn_0054d84c(u8); u8 fn_000fde80(void*, int, int, int, void*, int, int); extern struct G { char p[128]; void* x; }* g_00144738_0; }
extern "C" {
extern "C" int fn_00144738(u32 k) { void* p = fn_0054bb50(k); if (!p) return 0; void* x = g_00144738_0->x; union { u64 q; struct { bool f; u32 v; } s; } r; r.q = 0; r.s.f = 1; r.s.v = k; return fn_000fde80(x, 0, 4354, 8, &r, 2, fn_0054d84c(fn_00562e00(p))); }
}
