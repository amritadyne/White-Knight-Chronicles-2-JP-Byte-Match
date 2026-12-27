#include "wkc2.h"
#include "wkc2.h"
struct S { char p0[204]; int a; float b, c; u16 d, e; float f; s16 z8, g; char p1[16]; float h, i; u8 j; char p2[11]; float k; };
extern "C" { static void __attribute__((noinline)) stub_008f08f4(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void __attribute__((noinline)) stub_008f08fc(S* a, float f, float g) { asm volatile("" : : "r"(a), "f"(f), "f"(g)); }
extern "C" void __attribute__((noinline)) stub_008f0910(S* a, float f, float g) { asm volatile("nop" : : "r"(a), "f"(f), "f"(g)); }
extern "C" void fn_008f091c(S* s, u16 k) { s->a = 1; s->b = 0.3f; s->c = 0.0f; s->d = k <= 3 ? 3 : k; s->e = k <= 2 ? 2 : k; s->f = 32.0f; s->i = 0.1f; s->h = 0.0f; s->k = 0.0f; s->j = 0; stub_008f08f4(s, 0); stub_008f08fc(s, 0.0f, 0.0f); stub_008f0910(s, 0.0f, 0.0f); s->g = 0; }
