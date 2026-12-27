#include "wkc2.h"
#include "wkc2.h"
struct M { char p[404]; u32 v; }; struct S { char z[46]; u16 i; char z1[72]; u32 k; }; extern "C" { extern const float g_011af8c4; u32 fn_00048e64(M*, int, u32); void fn_0004e14c(M*, u32, u32, int, s16*, s16*); void fn_0004e6c8(M*, u32, u32, s16, s16); void fn_0004fbe4(M*, u32, u32, float, float, int); }
extern "C" int fn_006476e4(S* s, int z, M* m) { if (!m) return 3; s16 x, y; u16 h = s->i; u32 v = m->v; fn_0004e14c(m, v, fn_00048e64(m, 629, 1320) + (s16)h, 0, &x, &y); x -= 42; y -= 21; fn_0004e6c8(m, v, s->k, x, y); fn_0004fbe4(m, v, s->k, 1.0f, g_011af8c4 * 2.0f, 1); return 3; }
