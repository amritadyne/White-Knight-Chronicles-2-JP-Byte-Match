#include "wkc2.h"
#include "wkc2.h"
struct E { char p[404]; u32 r; }; struct S { char z[192]; int st; u32 id; char z1[16]; u32 k; char z2[16]; s16 x, y; }; extern "C" { u32 fn_00bc8c70(E*, int, u32); void fn_00bc8cc0(E*, u32, u32, int, s16*, s16*); void fn_00bc89b0(E*, u32, u32, s16, s16); }
extern "C" void fn_00910af0(S* s, E* e, s16 i) { u32 r = e->r; int st = s->st; u32 n = 0; if (st == 0) n = fn_00bc8c70(e, 260, s->k) + i; else if (st == 1) n = fn_00bc8c70(e, 369, s->k) + i; fn_00bc8cc0(e, r, n, 0, &s->x, &s->y); s->x -= 40; s->y -= 24; fn_00bc89b0(e, r, s->id, s->x, s->y); }
