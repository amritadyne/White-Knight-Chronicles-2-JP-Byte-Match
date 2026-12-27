#include "wkc2.h"
#include "wkc2_vmath.h"
struct E { int z; int k; char z0[26]; u8 on; char z1[13]; vf4 v; char z2[48]; }; struct S { char z[5344]; E a[3]; char z1[64]; E b[128]; int c; };
extern "C" { void fn_00bc31a0(int, int); void fn_00bc31b0(int); }
extern "C" { static void __attribute__((noinline)) stub_0001d9f8(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_0001da60(S* s, int all) { for (int i = 0; i < 128; i++) if (s->b[i].on) { if (all) fn_00bc31a0(s->b[i].k, 0); else fn_00bc31a0(s->b[i].k, 1); } fn_00bc31b0(0); stub_0001d9f8(s, 0); }
