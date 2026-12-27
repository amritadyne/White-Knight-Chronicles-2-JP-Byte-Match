#include "wkc2.h"
#include "wkc2.h"
struct M { char p[404]; u32 v; }; struct S { char z[116]; u32 k; }; extern "C" { u8 fn_000438ac(M*, S*); u8 fn_0004ff0c(M*, u32, u32); void fn_0004fb48(M*, u32, u32, float, float, float, int); void fn_00044168(M*, u32, u32, float); }
extern "C" int fn_005e2468(S* s, int z, M* m) { if (!m) return 1; u32 v = m->v; if (fn_000438ac(m, s)) { fn_0004fb48(m, v, s->k, 0.0f, 1.0f, 0.25f, 8); fn_00044168(m, v, 142, 1.0f); return 2; } return fn_0004ff0c(m, v, s->k) ? 2 : 3; }
