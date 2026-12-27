#include "wkc2.h"
#include "wkc2.h"
struct A8 { int a, b, c; }; struct P; struct U; struct X; struct WW { char z[856012]; char* x; U* get() { return x ? (U*)(x + 21216) : 0; } }; struct GA { char z[128]; WW* w; }; struct GB { char z[8]; char k[2416]; P* p; }; extern "C" { GB g_014fea88; extern GA* g_014a54b8; void fn_00c2e134(char*); void fn_000f7898(U*); void fn_005b1e8c(P*); A8 fn_0002b48c(int); void fn_00c2e378(P*, A8, P*); static void __attribute__((noinline)) stub_0054e110() { __asm__ volatile (""); } }
extern "C" void fn_0054e5e0() { fn_00c2e134(g_014fea88.k); stub_0054e110(); U* u = g_014a54b8->w->get(); if (u) fn_000f7898(u); if (g_014fea88.p) { fn_005b1e8c(g_014fea88.p); fn_00c2e378(g_014fea88.p, fn_0002b48c(23), g_014fea88.p); g_014fea88.p = 0; } }
