#include "wkc2.h"
struct Hs { u32 m_0; u32 m_4; u16 (*m_8)[2]; };
static void __attribute__((noinline)) stub_00a4516c(Hs**) { __asm__ volatile ("" : : : "memory"); }
static inline int m1(int b) { return 1 << b; }
void f(const u8* p, u32 n, u32 s, u16* o, u32* cnt, Hs* t) { if (!p) return; if (!t) stub_00a4516c(&t); if (t->m_0 && t->m_4 > s) { u16 k = 0; for (u32 i = 0; i < n; i++) { for (int b = 0; b < 8; b++) { u16 c = s + i * 8 + b; u32 m = 1 << b; if (p[i] & m) { if (c >= t->m_4) o[k] = 0xffff; else o[k] = t->m_8[c][0]; k++; } } } *cnt = k; } else { *o = 0xffff; *cnt = 1; } }
// as ._Z1fPKhjjPtPjP2Hs 00a457f0
