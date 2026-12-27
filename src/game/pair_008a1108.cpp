#include "wkc2.h"
struct E { int z; int id; char p[92]; }; struct S { E e[64]; char y[2]; u16 n; };
extern "C" { static void __attribute__((noinline)) stub_008a0e80(S* a0, E* a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" void fn_008a1108(S* s, int id) { if (s->n) for (int i = 0; i < 64; i++) if (s->e[i].id == id) stub_008a0e80(s, &s->e[i]); }
