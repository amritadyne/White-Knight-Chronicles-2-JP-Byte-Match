#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct D1 : D { }; struct M { char p[14724]; int k; }; struct X { u32 z; void* v; }; struct S { char p[36]; M* m; char q[468]; u32 id; char q1[40]; u32 f; int st; char q2[16]; u16 h576; char q3[1312]; s16 h1890; char q4[525838]; u8 bb; };
static inline void cl(u32* p, u32 b) { *p &= ~b; }
extern "C" { u8 fn_006af06c(M*, int); void fn_006b07c8(M*, int, void*, u32, int, int, int); void fn_006ad3d8(M*); void fn_006ab868(M*); void fn_006aecd4(M*, D*, u32, u32, int); u8 fn_006aeafc(M*, D*, u32, u32); void fn_0004dfc8(D*, u32, u32, int, int); void fn_006ad5c8(M*, D*, u32, u32); void fn_006bbf5c(M*); u32 fn_006ab6d0(M*); void fn_006ca14c(M*, u32, s16, int, int, int, int, int); void fn_006b0ec8(M*, int, void*, int); u8 fn_0004ff0c(D*, u32, int); }
extern "C" int fn_007cd090(S* s, void*, D1* d, X* y) { u32 w = d->w; if (s->f & 256) { if (fn_006af06c(s->m, 11)) { cl(&s->f, 256); fn_006b07c8(s->m, 53, y->v, s->h576, 6, 1, 1); fn_006ad3d8(s->m); fn_006ab868(s->m); return 1; } return 4; }
if (s->f & 1) { cl(&s->f, 1); return 4; }
if (s->st == 1) { s->st = 2; for (int i = 0; i < 4; i++) fn_006aecd4(s->m, d, w, s->id + i, 0); return 4; }
if (s->st == 2) { if (!fn_006aeafc(s->m, d, w, s->id)) { fn_0004dfc8(d, w, 2, 1, 1); fn_0004dfc8(d, w, 42, 1, 1); fn_006ad5c8(s->m, d, w, 388); fn_006ad5c8(s->m, d, w, 440); fn_006ad5c8(s->m, d, w, 531); fn_006bbf5c(s->m); s->st = 3; if (s->bb) { u32 k = fn_006ab6d0(s->m); M* m = s->m; fn_006ca14c(m, k, s->h1890, m->k, 1, 3, 1, 0); } else fn_006b0ec8(s->m, 51, y->v, 3); } return 4; }
if (s->st == 3) { if (!fn_0004ff0c(d, w, 388)) s->st = 4; return 4; } if (s->st == 4) { s->st = 1; return 5; } return 4; }
