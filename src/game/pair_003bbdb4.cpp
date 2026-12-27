#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[48]; void* a; char p1[244]; void* b; };
extern "C" { u8 fn_0045cde8(void*); void fn_00416d78(void*, int); } struct S { char z[4868]; u8 lv; };
extern "C" int fn_003bbdb4(S* s, s8 d) { if (!g_014a54b8->g) return 0; Y8* y = g_014a54b8->g->y; s16 m = 99; if (y->a) m = fn_0045cde8(y->a); int v = s->lv + d; int r = 1; if (v > 0) { r = m; if (v <= m) r = v; } s->lv = r; if (y->b) fn_00416d78(y->b, 8); return s->lv; }
