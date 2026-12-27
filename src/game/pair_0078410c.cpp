#include "wkc2.h"
extern "C" { extern u32 g_any; struct M { char p[14716]; int id; }; struct W { char p[404]; u32 v; }; int fn_006aed80(M*, W*, u32, int, int); bool fn_006aeafc(M*, W*, u32, int); void __attribute__((noinline)) stub_007838f0(void*, W*) { g_any++; }
struct A { char p[528]; M* m; char q[460]; int st; };
extern "C" int fn_0078410c(A* a, int, W* w) { u32 v = w->v; stub_007838f0(a, w); if (a->st == 1) { fn_006aed80(a->m, w, v, 1760, 1); a->st = 2; return 2; } if (a->st != 2) { if (a->st == 3) { a->st = 1; return a->m->id != 43 ? 1 : 3; } } else { if (!fn_006aeafc(a->m, w, v, 1760)) { a->st = 3; return 2; } } return 2; } }
