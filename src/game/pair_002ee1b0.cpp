#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[36]; void* l; };
struct R { char z[8]; bool on; }; extern "C" { R* fn_0047e0d4(void*, void*); R* fn_0047e3e8(void*, void*); }
extern "C" int fn_002ee1b0(void*, void* a) { if (a && g_014a54b8->g && g_014a54b8->g->y && g_014a54b8->g->y->l) { void* l = g_014a54b8->g->y->l; R* r = fn_0047e0d4(l, a); if (!r) r = fn_0047e3e8(l, a); if (r) return !r->on; } return 1; }
