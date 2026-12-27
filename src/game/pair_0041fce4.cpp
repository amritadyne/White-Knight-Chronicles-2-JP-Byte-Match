#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[228]; void* a; char p1[32]; void* l; };
struct P { int z; u32 k; }; extern "C" u8 fn_003db554(void*, u32);
extern "C" int fn_0041fce4(void*, int k, P* p) { if (g_014a54b8->g && g_014a54b8->g->y) { Y8* y = g_014a54b8->g->y; void* a = y->a; void* l = y->l; if (a && l) { int m[3] = { 1, 2, 4 }; return (fn_003db554(l, p->k) & m[k]) != 0; } } return 0; }
