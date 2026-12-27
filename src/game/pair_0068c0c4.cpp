#include "wkc2.h"
struct E { int id; char p[104]; }; struct S { E e[32]; };extern "C" { static void __attribute__((noinline)) stub_0068aba4(E* p0) { __asm__ volatile ("" : : "r"(p0)); } } 
extern "C" void fn_0068c0c4(S* s, int id) { for (int i = 0; i < 32; i++) if (s->e[i].id == id) stub_0068aba4(&s->e[i]); }
