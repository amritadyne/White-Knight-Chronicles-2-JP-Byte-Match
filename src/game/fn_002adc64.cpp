#include "wkc2.h"
#include "wkc2_ref.h"
struct K { u32 a, b, c; };
extern "C" void stub_any();
extern "C" void fn_00035ad4(u32);
extern "C" K fn_0002b48c(int);
extern "C" void fn_00c1590c(void*, K, void*, u32);
extern "C" void fn_00c15894(void*, K, void*, u32);
extern "C" void fn_00c1581c(void*, K, void*, u32);
struct Vo { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); }; struct Gs { int a; Vo* p; void rel() { if (p) { p->v3(); if (p) p->v1(); } p = 0; } }; extern "C" Gs g_014e17a8;
template <class X> struct Bf { X* p; u32 n; };
struct X1 { char c[152]; }; struct X2 { char c[32]; }; struct X3 { char c[8]; };
struct A { Bf<X1> a; Bf<X2> b; Bf<X3> c; int h; char p[272]; Res f300; u32 f304; bool f308; };
extern "C" void fn_002adc64(A* t) { g_014e17a8.rel(); if (t->a.p) { fn_00c1590c(t->a.p, fn_0002b48c(t->h), t->a.p, t->a.n * sizeof(X1)); t->a.p = 0; t->a.n = 0; } if (t->b.p) { fn_00c15894(t->b.p, fn_0002b48c(t->h), t->b.p, t->b.n * sizeof(X2)); t->b.p = 0; t->b.n = 0; } if (t->c.p) { fn_00c1581c(t->c.p, fn_0002b48c(t->h), t->c.p, t->c.n * sizeof(X3)); t->c.p = 0; t->c.n = 0; } if (t->f308) { fn_00035ad4(t->f304); t->f308 = 0; t->f304 = -1; } t->f300 = Res(); }
