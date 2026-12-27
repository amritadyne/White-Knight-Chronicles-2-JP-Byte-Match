#include "wkc2.h"
struct T { char p[43360]; u8 b; }; struct S { int z, k; int y[2]; T* t; };
extern "C" { static void __attribute__((noinline)) stub_0011d428(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } 
extern "C" void fn_0011e460(S* s) { T* t = s->t; if (s->k == 1) { t->b = 1; } else { stub_0011d428(t, 0, 4407); t->b = 0; } }
