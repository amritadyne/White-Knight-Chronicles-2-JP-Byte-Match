#include "wkc2.h"
#include "wkc2.h"
struct E { void* a; int z; u16 k; }; struct S { int z[4]; void* a; u32 n; u32 i; E* e; }; extern S* g_014faab8;
extern "C" { static u8 __attribute__((noinline)) stub_00442f2c(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00443cb8(S* p0, u32 p1, u16 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" int fn_00444f40() { S* s = g_014faab8; if (stub_00442f2c(s)) { u16 i = s->i; if (i < s->n && s->a) { E* e = &s->e[i]; if (e) { stub_00443cb8(s, (u32)e->a, e->k); g_014faab8->i++; return 1; } } } return 0; }
