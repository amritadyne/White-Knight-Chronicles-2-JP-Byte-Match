#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_003fa97c(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct Q { char p[128]; int n; }; struct S { int z; Q* q; };
extern "C" void fn_003fa9d0(S* s, int d) { int n = d + s->q->n; if (d >= 0) { if (n < 0) n = 0x7fffffff; } else if (n < 0) n = 0; stub_003fa97c(s, n); }
