#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[24]; void* l; };
struct N { int z[2]; u16 v; }; struct T { char p0[6720]; u16 k; };
struct S { int z[2]; T* t; }; extern "C" N* fn_004595b8(void*, const char*, int);
extern "C" int fn_003d796c(S* s) { if (!s->t) return -1; if (!s->t->k) { N* n = fn_004595b8(g_014a54b8->g->y->l, "NowInEventMode", 1); if (n) s->t->k = n->v; else s->t->k = -1; } return (s16)s->t->k; }
