#include "wkc2.h"
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual u32 v4();  };
struct C { char p[12]; int k12; }; struct R { char p[36]; s16 h36; }; struct K8; struct K; struct K272 { char p[8]; K8* k8; }; struct K76; struct EE { char p[76]; K76* k76; char q[192]; K272* k272; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8; struct A; struct B; extern u8 g_0135b660, g_0135b654;
extern "C" C* fn_00bc3e60(O*, u8*, u8*, int);
extern "C" static O* __attribute__((noinline)) stub_003e44fc(A* p0, B* p1) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" R* fn_00468b64(K76*, u32, int);
extern "C" static K* __attribute__((noinline)) stub_003ea758(O* p0) { K* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int __attribute__((noinline)) stub_003e4b60(K8* p0, K* p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
extern "C" static void __attribute__((noinline)) stub_003e8fbc(K8* p0, u32 p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static inline C* cs(O* p) { return p ? (C*)fn_00bc3e60(p, &g_0135b660, &g_0135b654, 0) : 0; }
extern "C" int fn_003ea9f0(A* a, B* b) { E8* w = g_014a54b8->k108; if (!w) return 0; EE* e = w->k8; if (!e) return 0; K272* q = e->k272; if (!q) return 0; K8* k = q->k8; if (!k) return 0; K76* t = e->k76; O* o = stub_003e44fc(a, b); if (!o) return 0; C* c = cs(o); if (!c) return 0; R* r = fn_00468b64(t, o->v4(), 1); if (!r) return 0; s16 d = r->h36 - c->k12; if (!d) return 0; int m = stub_003e4b60(k, stub_003ea758(o), 0, 0); if (m > d) { c->k12 = r->h36; stub_003e8fbc(k, o->v4(), d); } else { c->k12 += m; stub_003e8fbc(k, o->v4(), 255); } return 1; }
