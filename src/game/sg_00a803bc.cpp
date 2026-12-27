#include "wkc2.h"
struct Nd_00a803bc { Nd_00a803bc* m_0; Nd_00a803bc* m_4; int m_8; };
template<class T_00a803bc> static inline Nd_00a803bc* nxt(Nd_00a803bc* s) { Nd_00a803bc* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
struct Dv_00a803bc : Nd_00a803bc { int m_12; u8 m_16, m_17; }; struct Gd_00a803bc { char z[68]; Nd_00a803bc m_68; }; extern Gd_00a803bc g_01534b84_;
extern "C" { static int __attribute__((noinline)) stub_00a80090(Dv_00a803bc*, int, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00a8023c(Dv_00a803bc*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a803bc() { Dv_00a803bc* d = (Dv_00a803bc*)nxt<Dv_00a803bc>(&g_01534b84_.m_68); while (d) { Nd_00a803bc* n = nxt<Dv_00a803bc>(d); if (d->m_17 && stub_00a80090(d, 2, 1)) stub_00a8023c(d); d = (Dv_00a803bc*)n; } }
// as ._Z10f_00a803bcv 00a803bc
