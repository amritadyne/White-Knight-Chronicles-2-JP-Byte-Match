#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[232]; void* l; };
struct R { char z[28]; u8 b; char z1[3]; u32 a; char z2[12]; }; struct S { int z; u32 a; int z1[3]; u32 id : 24; u32 b : 8; }; extern "C" u8 fn_00422f38(void*, u32, u32, R*);
extern "C" int fn_003f1dcc(S* s) { R r; if (!s->id) return 1; int k = fn_00422f38(g_014a54b8->g->y->l, s->a, s->id, &r); if (k == 1 || k == 2) return 0; s->a = r.a; if (k != 3) s->b = r.b; s->id = 0; return 1; }
