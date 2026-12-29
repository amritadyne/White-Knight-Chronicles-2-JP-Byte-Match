#include "wkc2.h"
typedef unsigned long long u64; typedef long long s64;
#define NI __attribute__((noinline))
struct C { char p[16]; float f16; }; struct S { int z; char k4[276]; char k280[4048]; int k4328; char q[20]; void* k4352; char r[292]; float f4648; u8 b4652; };
extern "C" { void fn_000c03cc(void*); float fn_00bc36f0(float, int); void fn_0081fe18(void*, float); void fn_0004633c(void*, C*); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00816238(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_0081603c(S* a0) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_0081a168(S* a0) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0)); }

extern "C" int fn_0081b0c4(S* s, C* c) { fn_000c03cc(s->k4); if (s->k4328 == 3 && stub_0081603c(s)) { stub_0081a168(s); fn_0004633c(s->k280, c); }  if (s->b4652 && s->f4648 < 1.0f) { s->f4648 += c->f16 * 0.07f; float f = fn_00bc36f0(s->f4648 * 1.57079637f, 0); if (s->f4648 >= 1.0f) { s->f4648 = 1.0f; f = 0.9f; } else f *= 0.9f; if (s->k4352) fn_0081fe18(s->k4352, f); } else { if (s->f4648 >= 1.0f && s->f4648 < 2.0f) { float f = fn_00bc36f0(s->f4648 * 1.57079637f, 0) * 0.9f; s->f4648 += 0.06f / (s->f4648 * s->f4648) * c->f16; if (s->k4352) fn_0081fe18(s->k4352, f); if (f <= 0.1f) s->f4648 = 3.5f; } else if (s->f4648 >= 2.0f) { s->f4648 += c->f16 * 0.016f; if (s->f4648 >= 4.0f) s->f4648 -= 2.0f; float f = fn_00bc36f0((s->f4648 - 2.0f) * 3.14159274f, 0); if (s->k4352) fn_0081fe18(s->k4352, f * 0.4f + 0.5f); } } stub_00816238(s); return 0; }