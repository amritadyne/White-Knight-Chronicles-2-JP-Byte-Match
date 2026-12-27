#include "wkc2.h"
struct S { char p[1697]; u8 f; char r[66]; int k; };extern "C" { static void __attribute__((noinline)) stub_00899590(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" int fn_0089af8c(S* s, bool* o, int x, void* q) { if (s->f) *o = 1; switch (s->k) { case 5: case 7: *o = 1; } if (s->k == 9) { stub_00899590(s, q); s->k = 10; } return 1; }
