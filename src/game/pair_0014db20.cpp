#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_0014dadc(void* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } struct S { char p[3864]; u32 n; };
extern "C" u32 fn_0014db20(S* s) { u32 r; do { r = s->n; s->n = (r + 1) & 0x7fffffff; if (!s->n) s->n = 1; } while (stub_0014dadc(s, r)); return r; }
