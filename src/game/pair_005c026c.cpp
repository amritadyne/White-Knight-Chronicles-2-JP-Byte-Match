#include "wkc2.h"
struct K260; struct EE { char p[260]; K260* k260; };struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8;
extern "C" int fn_005a2b2c(float);
struct R { char p[2604]; u32 w; bool a() const { return (w >> 31) & 1; } bool b() const { return (w >> 24) & 1; } bool c() const { return (w >> 29) & 1; } bool d() const { return (w >> 28) & 1; } }; struct WW { char p[276]; u16 h276; }; struct GG { WW* k0; }; extern GG* g_014fae3c; struct T; struct K8 { char p[20928]; T* k20928; }; struct X; struct S { int z; X* k4; K8* k8; }; struct D { char p[8]; int k8; char q[3]; u8 b15; char r; u8 b17; char t[2]; u32 k20, k24, k28, k32; }; struct O { D* k0; void rs() { k0->k8 = fn_005a2b2c(0.0f); k0->b17 = 0; k0->k20 = 0; k0->k24 = 0; k0->k28 = 0; k0->k32 = 0; } }; struct Bf { char p[16]; };
extern "C" R* fn_0040b90c(K260*);
extern "C" u32 fn_00549a84(T*, int);
extern "C" void fn_005498c4(T*, u32);
extern "C" static void __attribute__((noinline)) stub_005bc5b4(O* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_005bca14(Bf* p0, X* p1, int p2, int p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }

extern "C" void fn_005c026c(S* s, O* o) { R* r = fn_0040b90c(g_014a54b8->k108->k8->k260); WW* w = g_014fae3c->k0; X* x = s->k4; if (!r) return; bool f1 = r->b(); bool f0 = r->a(); bool f2 = r->c(); u16 h = w->h276; if (f0) return; if (f1 && h != 339) { T* t = s->k8->k20928; fn_005498c4(t, fn_00549a84(t, 0)); stub_005bc5b4(o, 8); o->k0->b15 = 0; o->rs(); } else if (r->c()) { Bf b; stub_005bca14(&b, x, 4, 0, 0); stub_005bc5b4(o, 9); o->rs(); } else if (r->d()) { o->k0->b15 = 10; stub_005bc5b4(o, 10); o->rs(); } }
