#include "wkc2.h"
struct S;
extern "C" { static void __attribute__((noinline)) stub_0019f5b4(S* a0, int a1) { __asm__ volatile ("" : : "r"(a0), "r"(a1)); } }
extern "C" { static void __attribute__((noinline)) stub_0019efd4(S* a0) { __asm__ volatile ("" : : "r"(a0)); } }
struct E { int id; char p[12]; }; struct S { E e[16]; };
extern "C" int fn_0019f654(S* s, int id) { int n = 0; for (int i = 0; i < 16; i++) if (s->e[i].id == id) { stub_0019f5b4(s, i); n++; } stub_0019efd4(s); return n; }
