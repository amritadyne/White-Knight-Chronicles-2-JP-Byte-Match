#include "wkc2.h"
#include "wkc2.h"
struct M { char p[404]; u32 v; }; struct S { char z[1404]; u32 k; char z1[136]; int st; }; extern "C" { extern const float g_011af8e0; void fn_00bc8d90(M*, u32, u32, float, float, float, int); void fn_00bc8160(M*, u32, u32, float); u8 fn_00bc8150(M*, u32, u32); }
extern "C" int fn_0086ba10(S* s, int z, M* m) { u32 v = m->v; if (s->st == 1) { fn_00bc8d90(m, v, s->k, 0.0f, 1.0f, g_011af8e0, 1); fn_00bc8160(m, v, 772, 1.0f); fn_00bc8160(m, v, 699, 1.0f); s->st = 2; return 2; } if (s->st == 2) { if (!fn_00bc8150(m, v, 699)) s->st = 3; } if (s->st == 3) { s->st = 1; return 3; } return 2; }
