#include "wkc2.h"
struct D { char p[404]; u32 w; }; struct M; struct S { char p[36]; M* m; char q[156]; u32 k196; char r[4]; u32 k204; int st; }; extern "C" { u8 fn_00bc8150(D*, u32, u32); void fn_00bc8e30(D*, u32, u32, float); void fn_008400c0(M*, S*, int, int); }
extern "C" int fn_00852828(S* s, void*, D* d) { u32 w = d->w; if (s->st == 1) { s->st = 2; fn_00bc8e30(d, w, s->k196, 1.0f); fn_00bc8e30(d, w, s->k204, 1.0f); } else if (s->st == 2) { if (!fn_00bc8150(d, w, s->k204)) s->st = 3; } if (s->st == 3) { s->st = 1; fn_008400c0(s->m, s, 3, -1); return 5; } return 4; }
