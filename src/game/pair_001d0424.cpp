#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_001cf4ec(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct T { int a, b; u32 v; int c, d; }; struct Q { T* p; T* g(u16 i) { return p ? p + i : 0; } }; struct S; struct E { char p[4]; Q* q; char r[28]; T* g(u16 i) { return q->g(i); } }; struct S { char p[1068]; E e[4]; };
extern "C" void fn_001d0424(S* s, int i, u16 j) { stub_001cf4ec(s, s->e[i].g(j)->v); }
