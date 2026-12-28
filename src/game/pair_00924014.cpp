#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct O; struct X { u32 z; void* v; }; struct S { char p[36]; O* o; char q[104]; int st; u32 f; };
extern "C" { void fn_008f821c(O*); void fn_008fb04c(O*); void fn_008fada0(O*, D*, int, int, float); void fn_008f90b4(O*, int, void*, int); u8 fn_00bcba30(D*, u32, int); }
static inline void cl(u32* p, u32 b) { *p &= ~b; }
extern "C" int fn_00924014(S* s, void*, D1* d, X* y) { u32 w = d->w; if (s->st == 0) { fn_008f821c(s->o); fn_008fb04c(s->o); fn_008fada0(s->o, d, 346, 0, 1.0f); s->st = 1; return 4; } if (s->st == 1) { if (!fn_00bcba30(d, w, 346)) s->st = 2; return 4; } if (s->st == 2) { s->st = 0; if (s->f & 1) { cl(&s->f, 1); fn_008f90b4(s->o, 8, y->v, 0); } } return 5; }
