#include "wkc2.h"
#include "wkc2.h"
struct E { void* p; u16 a, b; void* n; char z[36]; }; struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[276]; void* l; };
extern "C" { E* fn_00bcc620(void*); int fn_00bcc630(void*); E* fn_00bcc750(void*, void*); void fn_00bcc810(void*, u16); }
extern "C" void* fn_009568f4(void*, u16 k) { void* l = g_014a54b8->g->y->l; E* e = fn_00bcc620(l); E* z = e + fn_00bcc630(l); for (; e < z; e++) if (e->a == k) return e->p; return 0; }
