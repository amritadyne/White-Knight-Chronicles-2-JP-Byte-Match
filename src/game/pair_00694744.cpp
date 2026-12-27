#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[272]; void* l; };
struct Mm { char z[404]; void* h; }; extern "C" { u8 fn_0040404c(void*); void fn_0004cf10(Mm*, void*, u32, u32, int); }
extern "C" void fn_00694744(void*, Mm* m) { void* h = m->h; u32 n; switch (fn_0040404c(g_014a54b8->g->y->l)) { case 1: n = 3; break; case 2: n = 1; break; case 3: n = 2; break; default: n = 0; break; } fn_0004cf10(m, h, 124, n, 0); fn_0004cf10(m, h, 129, n, 1); fn_0004cf10(m, h, 127, n, 1); }
