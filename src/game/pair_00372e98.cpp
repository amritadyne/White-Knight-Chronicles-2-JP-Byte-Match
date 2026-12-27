#include "wkc2.h"
#include "wkc2.h"
struct E8 { int a, b; }; struct L { char z[52]; E8* e; int z1; u32 n; }; struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[108]; L* l; };
struct P { int z[3]; u32 k; }; extern "C" u8 fn_0043036c(L*, u32);
extern "C" u32 fn_00372e98(void*, P* p) { if (!p || !g_014a54b8->g || !g_014a54b8->g->y || !g_014a54b8->g->y->l) return -1; L* l = g_014a54b8->g->y->l; u32 i = fn_0043036c(l, p->k); int r = 255; if (i < l->n) r = (l->e[i].b << 8) | 255; return r; }
