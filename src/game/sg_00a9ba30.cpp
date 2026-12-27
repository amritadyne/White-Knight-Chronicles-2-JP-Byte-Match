#include "wkc2.h"
struct Nd_00a9ba30 { Nd_00a9ba30* m_0; Nd_00a9ba30* m_4; int m_8; };
template<class T_00a9ba30> static inline T_00a9ba30* nxt(Nd_00a9ba30* s) { Nd_00a9ba30* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a9ba30*)n; }
struct Iv_00a9ba30 { char z[16]; Iv_00a9ba30* m_16; short m_18_; }; struct Rx_00a9ba30 { char z[18]; short m_18; }; struct Tk_00a9ba30 : Nd_00a9ba30 { char z12[14]; short m_26; char z28[57]; u8 m_85; }; struct Sx_00a9ba30 { Rx_00a9ba30* z; }; struct Rh_00a9ba30 { char z[16]; Rx_00a9ba30* m_16; }; struct Sq_00a9ba30 : Nd_00a9ba30 { int m_12; Rx_00a9ba30* m_16; Nd_00a9ba30 m_20; }; struct Gq_00a9ba30 { int a; Nd_00a9ba30 m_4; }; extern Gq_00a9ba30 g_01538acc_; struct Cm_00a9ba30 { int m_0, m_4, m_8; int z[13]; }; extern "C" void fn_00a843c4(int, Cm_00a9ba30*);
extern "C" { static void __attribute__((noinline)) stub_00a97ef0(Tk_00a9ba30*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a9ba30(Sq_00a9ba30* s, Cm_00a9ba30* q) { int v = q->m_4; int n = v ? s->m_12 | 4 : s->m_12 & ~4; if (s->m_12 != n) { s->m_12 = n; for (Tk_00a9ba30* t = nxt<Tk_00a9ba30>(&s->m_20); t; t = nxt<Tk_00a9ba30>(t)) { Cm_00a9ba30 c; c.m_0 = 21; c.m_4 = v; fn_00a843c4(t->m_26, &c); } } }
// as ._Z10f_00a9ba30P11Sq_00a9ba30P11Cm_00a9ba30 00a9ba30
