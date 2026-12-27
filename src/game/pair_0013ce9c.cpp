#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct R { u32 id; int z; void* p; }; struct Y8 { char p0[96]; void* a; void* b; char p1[172]; void* l; };
struct Ar { u32 k; u16 a; u8 b, c; }; struct Ev { char z[20]; Ar* a; }; struct C { char z[216]; void* h; }; extern C* g_014fae3c; extern "C" { R* fn_003d11f8(void*, u32, int); void* fn_004357a0(void*, void*, u32); void* fn_0044a924(void*, u32); void fn_00bc5700(void*, void*, R*, s8, s8, s16); }
extern "C" void fn_0013ce9c(Ev* v) { Ar* a = v->a; __typeof__(g_014a54b8->g->y) x_0 = g_014a54b8->g->y; Y8* y = x_0; R* r = fn_003d11f8(y->l, a->k, 0); if (r) { void* a1 = y->a; void* q; void* p = r->p; void* b = y->b; if (p) q = fn_004357a0(b, p, r->id); else q = fn_0044a924(a1, r->id); fn_00bc5700(g_014fae3c->h, q, r, a->b, a->c, a->a);}}
