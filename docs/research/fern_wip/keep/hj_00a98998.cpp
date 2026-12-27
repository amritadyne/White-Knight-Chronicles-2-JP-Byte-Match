#include "wkc2.h"
struct Cm { int m_0, m_4, m_8; int z[5]; };
static int __attribute__((noinline)) stub_00a97dfc(void*, u8*, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a988d8(void*, Cm*) { __asm__ volatile ("" : : : "memory"); }
void f(void* s, u8* p, int k, int v) { int c = stub_00a97dfc(s, p, k); Cm m; if (v) { m.m_0 = 2; m.m_4 = c; m.m_8 = 1; stub_00a988d8(s, &m); } else { m.m_0 = 4; m.m_4 = c; m.m_8 = v; stub_00a988d8(s, &m); } }
// as ._Z1fPvPhii 00a98998
