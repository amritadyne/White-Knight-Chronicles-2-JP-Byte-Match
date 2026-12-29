#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
extern "C" { int fn_000e95d4(u32); int fn_000e95a0(u32); int fn_000ea480(u32, u32, u32, int); int fn_000ea180(u32, int, u32); int fn_000ea390(u32, u32, ...); void fn_000ea240(u32, u32, ...); extern const char g_011b31d8[], g_011b3290[], g_011c3ec8[], g_011c3e98[], g_011c4028[], g_011c3ff8[]; void fn_000e956c(u32, int); void fn_000e9538(u32); void fn_000e950c(u32, int); void fn_000e94b0(u32); u32 fn_000e6c3c(u32); int fn_00bc4a20(const char*, u64, ...); }
#define UL(x) __builtin_expect(!!(x), 0)
#define PR(o, r, l) fn_00bc4a20(g_011c3e98, (u64)g_011b31d8 + o, (u32)(r), g_011c3ec8, l)
#define PS(o, r, l) fn_00bc4a20(g_011c3ff8, (u64)g_011b3290 + o, (u32)(r), g_011c4028, l)
struct S { char p[40]; u32 h; char q[56]; u32 a100, a104; char r[9]; bool on; int cl() { return fn_000e95a0((u32)this); } }; extern "C" int fn_01059968(u32); extern "C" int fn_000e5e68(S* s) { if (!s->on) return 0; int r = fn_01059968(s->h); if (r < 0) { PR(160, r, 205); return r; } s->h = 0; fn_000ea240(s->a104, s->a100, 0); s->a104 = 0; if (UL(s->cl())) { PR(160, -2, 214); return -2; } s->on = 0; return 0; }