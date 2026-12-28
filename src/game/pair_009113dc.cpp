#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct O; struct X { u32 z; void* v; }; struct S { char p[36]; O* o; char q[156]; u32 id; char q1[24]; int st; u32 f; };
extern "C" { void fn_008f821c(O*); void fn_008fb04c(O*); void fn_008fada0(O*, D*, int, int, float); void fn_008f8a50(O*, int, void*); void fn_00bc8110(D*, u32, u32, int, int); void fn_008f90b4(O*, int, void*, int); u8 fn_00bcba30(D*, u32, int); }
static inline void cl(u32* p, u32 b) { *p &= ~b; } static inline bool tk(S* s) { if (s->f & 1) { s->f &= ~1; return true; } return false; }
extern "C" int fn_009113dc(S* s, void*, D1* d, X* y) { u32 w = d->w; if (s->f & 2) { fn_008f8a50(s->o, 8, y->v); fn_00bc8110(d, w, s->id, 1, 0); return 1; }
int r = 5; if (s->st == 0) { fn_008f821c(s->o); fn_008fb04c(s->o); fn_008fada0(s->o, d, 234, 1, 1.0f); s->st = 1; r = 4; } else if (s->st == 1) { r = 4; if (!fn_00bcba30(d, w, 234)) s->st = 2; } else if (s->st == 2) { s->st = 0; if (s->f & 1) { u32* p = &s->f; *p &= ~1; fn_008f90b4(s->o, 8, y->v, 0); } r = 5; } else r = 5; return r;}
