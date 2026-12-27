#include "wkc2.h"
#include "wkc2.h"
struct M { char p[404]; u32 v; }; struct WW { char z[10204]; int a; char z1[8]; u16 b; char z2[70]; u64 x : 37, f : 1, r : 26; }; struct S { char z[36]; WW* w; char z1[100]; u8 k; }; extern "C" { void fn_00bc95c0(M*, u32, int); void fn_00bc8110(M*, u32, u32, int, int); }
extern "C" int fn_009099b4(S* s, int, M* m) { u32 v = m->v; s->w->b = 0; fn_00bc95c0(m, v, 357); s->w->f = 0; if (!s->k) fn_00bc8110(m, v, 122, 1, 0); s->w->a = -1; return 1; }
