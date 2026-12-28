#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct M { char p[15180]; s16 h0, h2; }; struct N4 { char p[264868]; bool b; }; struct X { u32 z; void* v; }; struct FT { char p[48]; float f; };
struct S { char p[36]; M* m; N4* n; char q[80]; u32 id; char q1[16]; s16 h148, h150; bool b152; char q2[11]; u32 f; int st; };
extern "C" { extern FT g_0150ae90; void fn_0004fbe4(D*, u32, u32, float, float, int); void fn_0004dfc8(D*, u32, u32, int, int); void fn_0004fe94(D*, u32, u32, float); void fn_0004fe48(D*, u32, u32); void fn_006bdb10(M*, int, void*); void fn_006b0ec8(M*, int, void*, int); u8 fn_0004ff0c(D*, u32, int); }
static inline void cl(u32* p, u32 b) { *p &= ~b; }
extern "C" int fn_007c8b20(S* s, void*, D1* d, X* y) { u32 w = d->w; 
if (s->f & 2) { cl(&s->f, 2); fn_0004dfc8(d, w, s->id, 1, 0); fn_0004fe94(d, w, s->id, 0.0f); s->b152 = 1; fn_006bdb10(s->m, 51, y->v); return 1; }
if (s->f & 1) { cl(&s->f, 1); fn_006b0ec8(s->m, 45, y->v, 3); { s16 z = s->h150; s16 x = s->h148; s->n->b = 1; M* m = s->m; m->h0 = x; m->h2 = z; } return 1; }
if (s->f & 8) { cl(&s->f, 8); fn_006b0ec8(s->m, 53, y->v, 0); fn_0004fe48(d, w, s->id); fn_0004fe94(d, w, s->id, 0.0f); s->b152 = 1; return 1; }
if (s->st == 1) { fn_0004fbe4(d, w, 2494, 0.0f, g_0150ae90.f, 4); s->st = 2; return 4; } if (s->st == 2) { if (!fn_0004ff0c(d, w, 2494)) s->st = 3; return 4; } if (s->st == 3) { s->st = 1; return 5; } return 4; }
