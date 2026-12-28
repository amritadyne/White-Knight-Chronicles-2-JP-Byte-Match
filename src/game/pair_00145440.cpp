#include "wkc2.h"
struct L { u32 a, b, c, d; }; struct Q { char p[21216]; char r[4]; }; struct R { char p[20932]; int k; }; struct G { char p[856012]; Q* q; }; struct GG { char p[128]; G* g; }; extern "C" { extern GG* g_00145440_0; u8 fn_000fde80(G*, int, int, int, L*, int, int); }
extern "C" {
extern "C" static inline R* get(G* g) { Q* q = g->q; return q ? (R*)q->r : 0; } int fn_00145440(u32 a, u32 b, u32 c, u32 d) { G* g = g_00145440_0->g; R* r = get(g); if (!r) return 0; L l; l.a = a; l.b = b; l.c = d; l.d = c; return fn_000fde80(g, 0, 4108, 16, &l, 2, r->k); }
}
