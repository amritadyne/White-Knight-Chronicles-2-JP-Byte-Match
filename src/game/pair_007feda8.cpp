#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct W2 { char p[32]; void* k32; void* k36; char q[232]; void* k272; }; struct G1 { char p[8]; W2* k8; }; struct G2 { char p[108]; G1* k108; char q[8]; void* k120; }; extern "C" { extern G2* g_014a54b8; }
struct K { char p[4570]; s16 h4570; }; struct S { char p[36]; K* k36; s16 h40, h42; char q[72]; void* k116; char r[84]; u8 b204; }; struct Wd { char p[404]; void* k404; }; struct X { int k0; u32 k4; }; struct Ev { int k0; u32 k4; };
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void* stub_007febec(S* a0, s16 a1) { void* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" { extern u32 g_0141f090, g_0141f098, g_0141f0a0; extern const float g_011af8f0; void* fn_00048e64(Wd*, int, int); void fn_0004e738(Wd*, void*, void*, s16); void fn_000210fc(void*, u32); void fn_0004fbe4(Wd*, void*, void*, float, float, int); u8 fn_007e60c0(K*); void fn_007e7d00(K*, Wd*, s16); void fn_007eb2e8(K*, Wd*, void*); void fn_007e9c38(K*); void fn_007e5b00(K*, Wd*, int); void fn_0004369c(Wd*, u32, int); }
extern "C" int fn_007feda8(S* s, void*, Wd* w, X* x, Ev* e) { if (!w) return 0; if (!e) return 0; if (s->b204) return 1; void* t = w->k404; void* snd = g_014a54b8->k120; u32 f = e->k4;
if (f & 1) { fn_0004e738(w, t, fn_00048e64(w, 220, 50), s->h42 * 32); fn_000210fc(snd, g_0141f090); return 1; }
if (f & 4) { fn_0004fbe4(w, t, s->k116, 0.0f, g_011af8f0, 1); fn_000210fc(snd, g_0141f0a0); fn_0004369c(w, x->k4, 4); return 1; }
if (f & 2) { fn_0004fbe4(w, t, s->k116, 0.0f, g_011af8f0, 1); if ((!fn_007e60c0(s->k36) || s->h42 != 0) && (fn_007e60c0(s->k36) || s->h42 != 1)) { fn_007e7d00(s->k36, w, s->h42); { void* v = stub_007febec(s, s->h42); fn_007eb2e8(s->k36, w, v); } fn_007e9c38(s->k36); s->k36->h4570 = 0; fn_007e5b00(s->k36, w, 0); } fn_000210fc(snd, g_0141f098); fn_0004369c(w, x->k4, 4); return 1; } return 1; }