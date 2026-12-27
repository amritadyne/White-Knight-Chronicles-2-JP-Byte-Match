#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char z[212]; int st; }; extern "C" { void fn_000441e0(E*, void*, u32, int); void fn_00044168(E*, void*, u32, float); u8 fn_00043f44(E*, void*, u32);
extern "C" int fn_00663aa8(S* s, int z, E* e) { if (!e) return 1; void* r = e->r; int k = s->st; if (k == 1) { fn_000441e0(e, r, 1006, 0); fn_000441e0(e, r, 338, 0); fn_00044168(e, r, 142, 1.0f); s->st = 2; return 2; } if (k == 2) { if (!fn_00043f44(e, r, 1006)) s->st = 3; return 2; } if (k == 3) { s->st = 1; return 3; } return 2; } }
