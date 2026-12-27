#include "wkc2.h"
#include "wkc2.h"
extern u8 g_0152df36; struct E { int z; u8 a, b; float t; }; struct S { char z[84]; int k; char z1[8]; u8 on; float t; };
extern "C" { static E* __attribute__((noinline)) stub_0032f368(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_0032f9dc(S* s) { if (!s->on) return 0; E* e = stub_0032f368(s, s->k); if (!e || e->a) return 0; if (!e->b && !g_0152df36) return 0; return !(s->t <= e->t); }
