#include "wkc2.h"
#include "wkc2.h"
extern u8 g_0152df1a, g_0152df6c, g_0152df6d;
struct S; struct Fa; struct Hh; struct Q8; struct P44; struct P68; struct Th;
struct A { char p0[124]; Fa* fa; S* s; Hh* h; char p1[4]; Q8* q; P44* m; char p2[20]; Th* th; };
extern A* g_014a54b8;
struct Y { char z[64]; int k; char z1[1944]; u32 z2 : 29; u32 b2 : 1; u32 b1 : 1; u32 b0 : 1; }; struct H8 { char z[21216]; Y y; };
static inline Y* yy(H8* h) { return h ? (Y*)((u32)h + 21216) : 0; }
extern int g_014a6300; struct S { char p0[856012]; H8* h; char p1[744]; u64 f; };
extern "C" void fn_00109290() { if (g_0152df1a || !g_0152df6c || !g_0152df6d) return; S* s = g_014a54b8->s; if (!s) return; if (!yy(s->h)->b1) { if (!yy(s->h)->k) return; int k = yy(s->h)->k; if (!g_014a6300) g_014a6300 = k; } s->f |= 0x8000; }
