#include "wkc2.h"
struct Nd_00a986a4 { Nd_00a986a4* m_0; Nd_00a986a4* m_4; int m_8; };
template<class T_00a986a4> static inline T_00a986a4* nxt(Nd_00a986a4* s) { Nd_00a986a4* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a986a4*)n; }
struct Iv_00a986a4 { char z[16]; Iv_00a986a4* m_16; short m_18_; }; struct Rx_00a986a4 { char z[18]; short m_18; }; struct Tk_00a986a4 : Nd_00a986a4 { char z12[14]; short m_26; char z28[57]; u8 m_85; }; struct Sx_00a986a4 { Rx_00a986a4* z; }; struct Rh_00a986a4 { char z[16]; Rx_00a986a4* m_16; }; struct Sq_00a986a4 : Nd_00a986a4 { int m_12; Rx_00a986a4* m_16; Nd_00a986a4 m_20; }; struct Gq_00a986a4 { int a; Nd_00a986a4 m_4; }; extern Gq_00a986a4 g_01538acc_; struct Cm_00a986a4 { int m_0, m_4, m_8; int z[13]; }; extern "C" void fn_00a843c4(int, Cm_00a986a4*);
extern "C" { static void __attribute__((noinline)) stub_00a97ef0(Tk_00a986a4*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a986a4(Rh_00a986a4* p, Cm_00a986a4* q) { int k = ((Rh_00a986a4*)p->m_16)->m_16->m_18; for (Sq_00a986a4* s = nxt<Sq_00a986a4>(&g_01538acc_.m_4); s; s = nxt<Sq_00a986a4>(s)) { if (s->m_16->m_18 == k) { for (Tk_00a986a4* t = nxt<Tk_00a986a4>(&s->m_20); t; t = nxt<Tk_00a986a4>(t)) { fn_00a843c4(t->m_26, q); } } } }
// as ._Z10f_00a986a4P11Rh_00a986a4P11Cm_00a986a4 00a986a4
