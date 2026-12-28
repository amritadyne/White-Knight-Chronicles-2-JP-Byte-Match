#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct X { u32 z; void* v; }; struct M; struct S { char f0[36]; M* m; char f1[84]; u32 id; char f2[20]; u32 f; }; struct GT { char p[64]; u32 m64; }; extern "C" { extern GT g_0150a15c; u32 fn_006ae4f0(M*, u32); void fn_006b102c(M*, int, void*, int); void fn_006b0ec8(M*, int, void*, int); void fn_0004dfc8(D*, u32, u32, int, int); void fn_006b0850(M*, int, void*, u32, u32, int); }
extern "C" int fn_0073e9cc(S* s, void*, D1* d, X* x) { u32 w = d->w;
if (s->f & 1) { fn_006b102c(s->m, 37, x->v, 0); fn_0004dfc8(d, w, s->id, 1, 0); return 1; }
if (s->f & 4) { fn_0004dfc8(d, w, s->id, 1, 0); M* m = s->m; fn_006b0850(m, 37, x->v, 3000, fn_006ae4f0(m, g_0150a15c.m64), 0); return 1; }
fn_006b0ec8(s->m, 2, x->v, 3); return 5; }
