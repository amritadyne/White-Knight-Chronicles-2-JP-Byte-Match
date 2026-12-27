#include "wkc2.h"
#include "wkc2.h"
struct M { char p[404]; u32 v; }; struct GA { char z[64]; u32 a; }; struct S { char z[288]; u32 k; char z1[1065]; u8 n; }; extern "C" { extern GA* g_014a54b8; u8 fn_000438ac(M*, S*); void fn_00bc3920(u32, int, int); void fn_0004fb48(M*, u32, u32, float, float, float, int); u8 fn_0004ff0c(M*, u32, u32); }
extern "C" int fn_006a0f58(S* s, int z, M* m) { if (!m) return 1; u32 v = m->v; if (fn_000438ac(m, s)) { fn_00bc3920(g_014a54b8->a, 6199, 3); for (u8 i = 0; i < s->n; i++) fn_0004fb48(m, v, i + s->k, 0.0f, 1.0f, 0.25f, 8); fn_0004fb48(m, v, 48, 0.0f, 1.0f, 0.25f, 8); fn_0004fb48(m, v, 49, 0.0f, 1.0f, 0.25f, 8); return 2; } if (fn_0004ff0c(m, v, s->k)) return 2; fn_0004fb48(m, v, 47, 0.0f, 1.0f, 0.25f, 8); return 3; }
