#include "wkc2.h"
struct GG { void* k0; void* k4; u32 z[3]; void* k20; }; struct TG { GG* g; }; extern TG g_014fae3c;
struct P { u8 n; u32 a[20]; };
extern "C" static bool __attribute__((noinline)) stub_0023425c(P* p0, u32 p1) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_002342ac(u32* p0, u8 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" { void fn_00bc5ef0(void*, u32, int); void* fn_00bc2f30(void*, int, u32); }
extern "C" u32 fn_002344c4(P* p, u8 mx) { if (!p->n) return 0; void* m = g_014fae3c.g->k20; u32 c = 0; if (!m) { fn_00bc2f30(p->a, 0, 80); p->n = 0; return c; } u32 k = p->n; if (mx != 0) { if (k <= 8) return 0; k = 8; } for (u32 i = 0; i < k;) { if (stub_0023425c(p, p->a[i])) { c++; fn_00bc5ef0(m, p->a[i], 0); stub_002342ac(p->a, p->n, i); p->n--; if (mx) { if (p->n <= k) break; } else k = p->n; } else i++; } return c; }
