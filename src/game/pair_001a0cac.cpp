#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_001a07a8(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" struct E { vec a, b; }; struct S { char p[236]; u32 n; E* e; }; extern "C" int fn_001a0cac(S* s, u32 n) { s->n = n; s->e = (E*)stub_001a07a8(n * 32, 16); if (!s->e) { s->n = 0; return 0; } for (u32 i = 0; i < s->n; i++) { __builtin_memset(&s->e[i], 0, 32); } return 1; }
