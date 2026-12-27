#include "wkc2.h"
typedef unsigned int u32; struct Pz_00a88908 { short a, m_2; int b[2]; u32 m_12; int c[2]; u32 m_24; int d[2]; int m_36; };
extern "C" { static void __attribute__((noinline)) stub_00a888d4(u32, int, int, int) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00a8889c(u32, int, int, int, int) { __asm__ volatile ("" : : : "memory"); } }
void f_00a88908(u32 v, Pz_00a88908* p, int n) { u32* m = (u32*)p->m_12; int* w = (int*)p->m_24; if (p->m_36 <= 3) { int c = n ? 8706 : 8709; for (int i = 0; i < p->m_2; i++) if ((1 << (i & 31)) & m[i >> 5]) stub_00a888d4(v, c, i, w[i]); return; } stub_00a8889c(v, n ? 8708 : 8711, (int)w, (int)m, p->m_2); }
// as ._Z10f_00a88908jP11Pz_00a88908i 00a88908
