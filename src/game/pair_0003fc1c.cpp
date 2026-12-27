#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0003fbf4(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct V { int k; union { float f; int i; }; void set(float v) { k = 1; f = v; } }; struct S { char p[24]; V* c; };
extern "C" void fn_0003fc1c(S* s, float v) { stub_0003fbf4(s); V* e = s->c; e->f = v; e->k = 1; s->c = e + 1; }
