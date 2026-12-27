#include "wkc2.h"
#include "wkc2.h"
struct H { char z[36]; void* h; }; struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[188]; H* h; };
struct E { int z; void* p; int z1[7]; }; struct S { int z[2]; int n; E* e; }; extern "C" void* fn_000331dc(void*, void*, int);
extern "C" int fn_00443988(S* s) { void* h = g_014a54b8->g->y->h->h; int n = s->n; E* e = s->e; for (int i = 0; i != n; i++, e++) { if (h) e->p = fn_000331dc(h, e->p, 1); else e->p = 0; } return 1; }
