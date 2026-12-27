#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_001273a0(void* p0, void* p1, void* p2, float p3, void* p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); } } struct E { char p[80]; }; struct S { E e[32]; u32 n; }; extern "C" void fn_00127464(S* s, u32 i, void* a, float b, void* c) { if (i < s->n) stub_001273a0(s, &s->e[i], a, b, c); }
