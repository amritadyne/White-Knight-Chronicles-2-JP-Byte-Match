#include "wkc2.h"
struct Nd_00a98834 { Nd_00a98834* m_0; Nd_00a98834* m_4; int m_8; };
template<class T_00a98834> static inline T_00a98834* nxt(Nd_00a98834* s) { Nd_00a98834* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a98834*)n; }
struct Iv_00a98834 { char z[16]; Iv_00a98834* m_16; short m_18_; }; struct Rx_00a98834 { char z[18]; short m_18; }; struct Tk_00a98834 : Nd_00a98834 { char z12[14]; short m_26; char z28[57]; u8 m_85; }; struct Sx_00a98834 { Rx_00a98834* z; }; struct Rh_00a98834 { char z[16]; Rx_00a98834* m_16; }; struct Sq_00a98834 : Nd_00a98834 { int m_12; Rx_00a98834* m_16; Nd_00a98834 m_20; }; struct Gq_00a98834 { int a; Nd_00a98834 m_4; }; extern Gq_00a98834 g_01538acc_; struct Cm_00a98834 { int m_0, m_4, m_8; int z[13]; }; extern "C" void fn_00a843c4(int, Cm_00a98834*);
extern "C" { static void __attribute__((noinline)) stub_00a97ef0(Tk_00a98834*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a98834(Sq_00a98834* s, Cm_00a98834* q) { int v = q->m_4; for (Tk_00a98834* t = nxt<Tk_00a98834>(&s->m_20); t; t = nxt<Tk_00a98834>(t)) { Cm_00a98834 c; c.m_0 = 8; c.m_4 = v; fn_00a843c4(t->m_26, &c); t->m_85 = 1; } }
// as ._Z10f_00a98834P11Sq_00a98834P11Cm_00a98834 00a98834
