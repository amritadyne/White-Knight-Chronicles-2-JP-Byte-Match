#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct E8 { int a, b, c, d; u32 e; int f; u8 st; char z[3]; int clr() { __builtin_memset(this, 0, 28); } }; struct Y { char z0[12780]; E8 e; char z1[8104]; void (*cb)(u32); char z2[16]; int id; }; struct H8 { char z[21216]; Y y; };
static inline Y* yy(H8* h) { return h ? (Y*)((u32)h + 21216) : 0; }
struct S { char p0[856012]; H8* h; };
struct Ar { int a, b; }; struct Ev { char z[20]; Ar* a; int z1; int id; };
extern "C" void fn_0013d398(Ev* v) { Y* y = yy(g_014a54b8->s->h); int a = v->a->a; E8* e = &y->e; int id = v->id; int b = v->a->b; if (e->st != 4 || e->c != a || e->b != id) return; if (b) { e->st = 5; return; } y->cb(e->d); e->clr();}
