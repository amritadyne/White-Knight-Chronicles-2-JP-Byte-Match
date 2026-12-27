#include "wkc2.h"
struct E { int id; u32 fl; char q[22]; bool on; char r[81]; }; struct S { char p[5748]; E e[128]; }; extern "C" { static int __attribute__((noinline)) stub_0001ce7c(void* p0, int p1, float p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "f"(p2)); return r; } }
extern "C" void fn_0001ce84(S* s, float f) { for (int i = 0; i < 128; i++) { if (s->e[i].on) if (s->e[i].fl & 1) stub_0001ce7c(s, s->e[i].id, f); } }
