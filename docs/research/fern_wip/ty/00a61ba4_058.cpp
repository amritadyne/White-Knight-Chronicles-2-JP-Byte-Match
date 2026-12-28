// flags: -O2
#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Pl { u32 m_0; int m_4; u32 m_8; int m_12; char* m_16; Nd* m_20; Nd* m_24; };
static int __attribute__((noinline)) stub_00a40024(void**, u32) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline void lk(char* c, u32 sz, int n) { Nd* v = 0; unsigned long long h__ = (u32)v; for (int i = 0; i < n; i++) { Nd* q = (Nd*)c; q->m_0 = v; q->m_4 = 0; if (v) ((Nd*)(u32)h__)->m_4 = q; v = q; c += sz + 12; } }
int f(Pl** o, u32 sz, u16 n) { if (!o) return -21; u32 st = sz + 12; u32 tot = st * n + 28; void* x; stub_00a40024(&x, tot); Pl* p = (Pl*)x; if (!p) { *o = p; return -22; } p->m_16 = (char*)p + tot; char* c = (char*)(p + 1); p->m_24 = (Nd*)c; lk(c, sz, n); p->m_0 = sz; p->m_4 = 0; p->m_8 = n; *o = p; return 0; }
// as ._Z1fPP2Pljt 00a61ba4
