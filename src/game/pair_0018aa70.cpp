#include "wkc2.h"
struct S { u32 a; int b; float x, y; u32 c, d, e, f; }; extern "C" static void __attribute__((noinline)) stub_0018aa40(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_0018aa70(S* s, u32 a, int b, float x, float y, u32 c, u32 d, u32 e, u32 f) { stub_0018aa40(s); if (b == -1 || (u32)a > 11) return; s->a = a; s->b = b; s->x = x; s->y = y; s->c = c; s->d = d; s->e = e; s->f = f; }
}
