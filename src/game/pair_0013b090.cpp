#include "wkc2.h"
extern "C" static int __attribute__((noinline)) stub_0013ad7c(void* p0, void* p1, void* p2, u32 p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
struct H { void* p; }; struct S { H* k0; u32 k4; H* k8; int k12; u32 k16; int k20; void* (*k24)(u32); void (*k28)(void*); };
extern "C" int fn_0013b090(S* s) { int n = stub_0013ad7c(s, 0, s->k0 ? s->k0->p : 0, s->k4); if (n <= 0) return 255; int a = n * 4; int z = a * 4 - a; H* h = (H*)s->k24(z & ~3); s->k8 = h; if (!h) { s->k16 = z; return 254; } s->k20 += z; s->k12 = stub_0013ad7c(s, h->p, s->k0 ? s->k0->p : 0, s->k4); if (s->k12 > 0) return 0; s->k28(s->k8 ? s->k8->p : 0); s->k8 = 0; return 255; }
