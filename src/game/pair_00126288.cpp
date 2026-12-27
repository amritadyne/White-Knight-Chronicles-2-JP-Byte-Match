#include "wkc2.h"
#include "wkc2.h"
extern u8 g_0152df1a, g_0152df6c, g_0152df6d;
struct S; struct Fa; struct Hh; struct Q8; struct P44; struct P68; struct Th;
struct A { char p0[124]; Fa* fa; S* s; Hh* h; char p1[4]; Q8* q; P44* m; char p2[20]; Th* th; };
extern A* g_014a54b8;
struct S9 { char z[564]; u8 on; }; extern "C" int fn_00129340(Hh*, int);
extern "C" int fn_00126288(S9* s) { int r = fn_00129340(g_014a54b8->h, 0); if (r == 3) return 1; if (r == 1) { s->on = 1; return 1; } if (r == 0 || r == 2) { s->on = 0; return 0; } return 1; }
