#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0001d3c8(void* a0, void* a1, void* a2) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2)); } }
struct E { int a[28]; }; struct S { char z[5344]; E b[3]; char z1[64]; E a[128]; char z2[112]; u64 zf : 32; u64 f : 1; u64 g : 31; }; extern "C" void fn_00bc3180(float);
extern "C" void fn_0001d474(S* s, int b) { for (s64 i = 0; i < 128; i++) stub_0001d3c8(s, &s->a[i], (void*)b); for (s64 i = 0; i < 3; i++) stub_0001d3c8(s, &s->b[i], (void*)b); if (b == 1) s->f = 1; fn_00bc3180(0.0f); }
