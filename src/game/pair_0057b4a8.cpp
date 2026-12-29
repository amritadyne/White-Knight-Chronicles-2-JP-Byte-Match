#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct M { void* k0; }; struct A { u8 p[8]; M* k8; void* k12; }; struct E { char p[7]; bool b7; int k8; }; struct X { u32 v; }; struct S { u32 k0; A* k4; int k8; u32 z; E* k16; float* k20; X* k24; void* k28; u32 y; u8 b36; }; struct T { u32 a; s16 b; u8 c; u32 d; int e; u32 f; u16 g; u16 h; }; struct AR { int n; X x[192]; };
extern "C" { void fn_005608f0(M*, X*, int); void fn_00bc2f30(void*, int, u32); void fn_005a26f4(X*, u32); void fn_005a1b64(X*, float); void fn_005a2578(X*, u16); void fn_0059a1f4(X*, s8); u32 fn_0055e574(void*); void fn_00563fa4(M*, X*, int); bool fn_0055a234(void*); s8 fn_0055ef14(M*, void*, T*, u8); int fn_005604ec(M*, u16, X*); int fn_0059a0f4(X*); int fn_00559934(void*); s8 fn_0059a1c4(X*); void fn_0056047c(M*, X*); }
AR g_01505410;
extern "C" void fn_0057b4a8(S* s) { void* h = s->k28; M* m = s->k4->k8; E* e = s->k16; float* q = s->k20; u32 k8 = s->k8; X* x = s->k24; int id = fn_00559934(h); void* p12 = s->k4->k12; float f = e->k8; u32 mk = 1 << e->b7; float f3 = *q; void* m0 = m->k0; u32 z = fn_0055a234(h);
if (f != 0.0f) { fn_005608f0(m, x, 0); fn_005a26f4(x, 0x3F1BA056); fn_005a2578(x, fn_00559934(h)); fn_005a1b64(x, f3); fn_0059a1f4(x, mk); fn_00563fa4(m, x, 0); }
else { X* a = g_01505410.x; fn_00bc2f30(a, 0, 768); int n = fn_005604ec(m, id, a); X* b = g_01505410.x; for (int i = 0; i != n; i++, b++) { if (fn_0059a0f4(b) == 0x3F1BA056 && fn_0059a1c4(b) == (u8)mk) fn_0056047c(m, b); } }
T t; int w = fn_0055a234(h); t.a = fn_0055e574(m0); t.c = 6; t.h = (u8)k8; t.b = id; t.f = w; t.e = s->k0; t.g = (u8)z; s->b36 = fn_0055ef14(m, p12, &t, s->b36); }