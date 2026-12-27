#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_003a6694(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } struct E { char p[880]; }; struct Q { char p[152688]; E e[80]; }; struct S { int z[2]; Q* q; };
extern "C" int fn_003a6760(S* s) { for (int i = 0; i < 80; i++) stub_003a6694(s, &s->q->e[i]); return 1; }
