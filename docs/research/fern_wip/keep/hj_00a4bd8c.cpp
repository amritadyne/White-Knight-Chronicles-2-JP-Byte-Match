#include "wkc2.h"
struct Bf { char z[64]; u32 m_64; }; struct Cx { char y[8]; int m_8; char z[140]; u32 (*m_152)(u32, u32, u32, const Bf*, u32); char x[12]; u32 (*m_168)(void*, u32); };
static int __attribute__((noinline)) stub_00a4a400() { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static Cx* __attribute__((noinline)) stub_00a4957c(void*) { Cx* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a4a448() { __asm__ volatile ("" : : : "memory"); }
static inline int g(int p, int b) { if (p == 65534) return b ? 50 : 2; if (p == 65535) return 11; return b ? 51 : 3; }
u32 f(void* h, int p, u32 k, const Bf* q, int b) { if (!q || q->m_64 > 1400) return 2; { u32 e = stub_00a4a400(); if (e) return e; } u32 r = 2; Cx* c = stub_00a4957c(h); if (c) { r = 0xcb2d; if (c->m_8 == 8) { u32 s = c->m_168(c, k); int t = b ? 50 : 2; if (p != 65534) { t = 11; if (p != 65535) t = b ? 51 : 3; } r = c->m_152(s, t, p, q, k); } } stub_00a4a448(); return r; }
// as ._Z1fPvijPK2Bfi 00a4bd8c
