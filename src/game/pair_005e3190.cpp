#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[272]; void* l; };
struct S { char p0[98]; s16 o; char p1[128]; s16 k; char p2[6]; int t; };
extern "C" int fn_003fa2e8(void*);
extern "C" void fn_005e3190(S* s) { void* l = g_014a54b8->g->y->l; switch (s->t) { case 2: case 3: s->k = fn_003fa2e8(l) + 2; break; case 4: s->k = fn_003fa2e8(l); break; case 5: s->k = fn_003fa2e8(l); break; } s->o = s->k; }
