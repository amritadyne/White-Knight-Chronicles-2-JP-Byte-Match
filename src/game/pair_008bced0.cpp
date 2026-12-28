#include "wkc2.h"
#include "wkc2.h"
struct P5 { char p0[4292]; int a; char p1[40]; int b; };
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[264]; void* l; };
struct C6 { void* x; }; extern C6* g_014fae3c; struct S { char p0[36]; P5* p; };
extern char g_011f7580[]; extern "C" { void fn_008ae62c(P5*, S*, int); void fn_00bc8520(void*, const char*, int); void fn_00bca950(void*, int); }
extern "C" int fn_008bced0(S* s) { P5* p = s->p; if (p) { if (p->b == 1) fn_008ae62c(p, s, 2); else p->a = 4; } Y8* y = g_014a54b8->g->y; if (y) { void* l = y->l; if (l) fn_00bc8520(l, g_011f7580, 0); } fn_00bca950(g_014fae3c->x, 3); fn_00bca950(g_014fae3c->x, 4); return 1; }
