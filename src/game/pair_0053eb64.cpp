#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[292]; u8 k; char p1[59]; float t; };
extern "C" void fn_00536e64(S*, float);
extern "C" void __attribute__((noinline)) stub_0053e304(S* s, float f) { asm volatile("" : : "r"(s), "f"(f)); }
extern "C" void __attribute__((noinline)) stub_0053e8b0(S* s, float f) { asm volatile("" : : "r"(s), "f"(f)); }
extern "C" void fn_0053eb64(S* s, float a) { if (s->t > 0.0f) { switch (s->k) { case 0: stub_0053e304(s, 1.0f); break; case 1: stub_0053e8b0(s, 1.0f); break; } s->t -= 1.0f; if (s->t < 0.0f) s->t = 0.0f; } fn_00536e64(s, a); }
