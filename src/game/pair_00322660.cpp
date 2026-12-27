#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[264]; void* l; };
extern "C" u8 fn_003d5ffc(void*, u16);
extern "C" u32 fn_00322660() { void* l = g_014a54b8->g->y->l; u32 m = 0; if (!fn_003d5ffc(l, 968)) return m; for (int i = 0; i < 31; i++) if (fn_003d5ffc(l, i + 969)) m |= 1 << i; return m; }
