#include "wkc2.h"
struct W { char p[6]; s16 k6, k8; }; struct K4 { char p[8048]; u32 k8048; }; struct H { char p[24]; int k24; }; struct R { char p[84]; union { u16 k84; u8 kb[2]; }; u16 gt() { return k84; } }; struct S { u32 k0; K4* k4; W* k8; char p[112]; H h; };
extern "C" static R* __attribute__((noinline)) stub_003c6e98(S* p0, u16 p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static int __attribute__((noinline)) stub_003c71b8(S* p0, int p1, void** p2, u32* p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
extern "C" static int __attribute__((noinline)) stub_003c7250(S* p0, u16 p1, void** p2, u32* p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
extern "C" int fn_00035700(u32);
extern "C" int fn_00035734(u32, void**, u32*);
extern "C" void* fn_003c9154(S* s, u32* out) { u32 n; void* p; if (out) *out = 0; if (s->k8->k6 >= 0) { R* r = stub_003c6e98(s, s->k8->k6); if (!r) return 0; p = 0; n = 0; stub_003c7250(s, r->k84, &p, &n); if (out) *out = n; return p; }
if (s->k8->k8 >= 0) { p = 0; n = 0; stub_003c71b8(s, 0, &p, &n); if (out) *out = s->k4->k8048; return p; } H* h = &s->h; if (h->k24 == -1) return 0; if (fn_00035700(h->k24) != 6) return 0; if (out) { p = 0;  fn_00035734(h->k24, &p, &n); *out = n; } p = 0; fn_00035734(h->k24, &p, &n); return p; }
