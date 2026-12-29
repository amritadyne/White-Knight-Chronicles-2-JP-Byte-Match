#include "wkc2.h"


extern "C" { int fn_00bc4a20(const char*, u64, ...); extern const char g_011b31d8[]; extern const char g_011c3e98[]; extern const char g_011c3ec8[]; }
#define LOGE(o, e, l) fn_00bc4a20(g_011c3e98, (u64)g_011b31d8 + 168, (u32)(e), g_011c3ec8, l)
struct S { char p[16]; int k16; char p1[12]; u8 b32; char p2[7]; u32 k40; char u[60]; u32 k104; bool b108, b109, b110; int k112; bool b116, b117; };
extern "C" static int __attribute__((noinline)) stub_000e3d1c(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" { int fn_01059928(u32, void*); int fn_000e947c(void*, void*, void*, int, int, int, const char*); extern char g_013826e0[]; extern const char g_011c3f80[]; }
extern "C" int fn_000e5f88(S* s) { int r = 0; if (!s->b117) return r; s->b116 = 1; s->b32 = 1; s->k16 = -5; s->b110 = 0; s->b108 = 0; s->k112 = 0; s->b109 = 1; r = stub_000e3d1c(s); if (r < 0) { LOGE(168, r, 149); return r; } r = fn_01059928(s->k40, s->u); if (r < 0) { LOGE(168, r, 155); return r; } r = fn_000e947c(s, (void*)g_013826e0, s, 700, 16384, 1, g_011c3f80); if (r < 0) { LOGE(168, r, 167); return r; } return s->k16; }
