#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0001cbe8(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" struct E { int id; u32 fl; char q[22]; bool on; char r[81]; }; struct S { char p[5748]; E e[128]; }; extern "C" void fn_0001ccc8(S* s) { for (int i = 0; i < 128; i++) { if (s->e[i].on) { if ((s->e[i].fl & 1) && !(s->e[i].fl & 4))  { stub_0001cbe8(s, s->e[i].id); return; } } } }
