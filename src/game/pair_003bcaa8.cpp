#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[264]; void* l; };
extern "C" u8 fn_003d5644(void*, int); struct S { char z[3882]; u8 b; };
extern "C" int fn_003bcaa8(S* s) { u8 r = 0; if (g_014a54b8->g && g_014a54b8->g->y) { void* l = g_014a54b8->g->y->l; if (l && fn_003d5644(l, 3)) r = fn_003d5644(l, 3); else r = s->b; } return r; }
