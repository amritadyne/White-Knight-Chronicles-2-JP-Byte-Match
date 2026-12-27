#include "wkc2.h"
struct Nd_00a980c4 { Nd_00a980c4* m_0; Nd_00a980c4* m_4; int m_8; };
template<class T_00a980c4> static inline T_00a980c4* nxt(Nd_00a980c4* s) { Nd_00a980c4* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a980c4*)n; }
struct Iv_00a980c4 { char z[16]; Iv_00a980c4* m_16; short m_18_; }; struct Rx_00a980c4 { char z[18]; short m_18; }; struct Tk_00a980c4 : Nd_00a980c4 { char z12[14]; short m_26; char z28[57]; u8 m_85; }; struct Sx_00a980c4 { Rx_00a980c4* z; }; struct Rh_00a980c4 { char z[16]; Rx_00a980c4* m_16; }; struct Sq_00a980c4 : Nd_00a980c4 { int m_12; Rx_00a980c4* m_16; Nd_00a980c4 m_20; }; struct Gq_00a980c4 { int a; Nd_00a980c4 m_4; }; extern Gq_00a980c4 g_01538acc_; struct Cm_00a980c4 { int m_0, m_4, m_8; int z[13]; }; extern "C" void fn_00a843c4(int, Cm_00a980c4*);
extern "C" { static void __attribute__((noinline)) stub_00a97ef0(Tk_00a980c4*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a980c4(Sq_00a980c4* s) { Tk_00a980c4* n; for (Tk_00a980c4* t = nxt<Tk_00a980c4>(&s->m_20); t; t = n) { n = nxt<Tk_00a980c4>(t); stub_00a97ef0(t); } }
// as ._Z10f_00a980c4P11Sq_00a980c4 00a980c4
