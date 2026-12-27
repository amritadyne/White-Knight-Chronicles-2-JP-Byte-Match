#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_001cf564(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct T { int a, b; u32 v; int c, d; }; struct Q { T* p; T* g(u32 i) { return p ? p + i : 0; } }; struct S { char p[1000]; Q* q; }; extern "C" void fn_001cf5a0(S* s, u16 i) { stub_001cf564(s, s->q->g(i)->v); }
