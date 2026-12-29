#include "wkc2.h"
struct GG { void* k0; void* k4; u32 z[3]; void* k20; }; struct TG { GG* g; }; extern TG g_014fae3c;
struct P { u8 n; u32 a[20]; };
extern "C" static bool __attribute__((noinline)) stub_0023425c(P* p0, u32 p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_002342ac(u32* p0, u8 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" { int fn_00bc5ef0(void*, u32, int); void* fn_00bc2f30(void*, int, u32); }
extern "C" int fn_00234330(P* p, int f) { if (!p->n) return 0; void* m = g_014fae3c.g->k20; if (!m) return 0; if (p->n > 8) { for (u32 i = 0; i != 8; i++) { if (stub_0023425c(p, p->a[i])) { { u32 v = p->a[i]; fn_00bc5ef0(m, v, 0); } stub_002342ac(p->a, p->n, i); p->n--; return 1; } } } if (!f) return 0; if (!p->n) return 0; fn_00bc5ef0(m, p->a[0], 0); stub_002342ac(p->a, p->n, 0); p->n--; return 1; }
