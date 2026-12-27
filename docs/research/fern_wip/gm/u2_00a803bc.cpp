#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline Nd* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
struct Dv : Nd { int m_12; u8 m_16, m_17; }; struct Gd { char z[68]; Nd m_68; }; extern Gd g_01534b84_;
static int __attribute__((noinline)) stub_00a80090(Dv*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a8023c(Dv*) { __asm__ volatile ("" : : : "memory"); }
void f() { Dv* d = (Dv*)nxt<Dv>(&g_01534b84_.m_68); while (d) { Nd* n = nxt<Dv>(d); if (d->m_17 && stub_00a80090(d, 2, 1)) stub_00a8023c(d); d = (Dv*)n; } }
// as ._Z1fv 00a803bc
