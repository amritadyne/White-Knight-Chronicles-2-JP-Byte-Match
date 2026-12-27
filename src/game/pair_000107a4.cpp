#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0001070c(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } extern "C" { static void __attribute__((noinline)) stub_00010748(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct E { char p[93956]; }; struct S { E e[2]; char q[0]; int i; int k; int z[2]; u8 on; };
extern "C" void fn_000107a4(S* s) { if (s->on) stub_0001070c(&s->e[s->i]); else stub_00010748(&s->e[s->i]); if (s->k) s->k = 0; }
