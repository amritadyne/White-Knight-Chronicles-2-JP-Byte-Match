#include "wkc2.h"
struct Nd_00a988d8 { Nd_00a988d8* m_0; Nd_00a988d8* m_4; int m_8; };
template<class T_00a988d8> static inline T_00a988d8* nxt(Nd_00a988d8* s) { Nd_00a988d8* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a988d8*)n; }
struct Iv_00a988d8 { char z[16]; Iv_00a988d8* m_16; short m_18_; }; struct Rx_00a988d8 { char z[18]; short m_18; }; struct Tk_00a988d8 : Nd_00a988d8 { char z12[14]; short m_26; char z28[57]; u8 m_85; }; struct Sx_00a988d8 { Rx_00a988d8* z; }; struct Rh_00a988d8 { char z[16]; Rx_00a988d8* m_16; }; struct Sq_00a988d8 : Nd_00a988d8 { int m_12; Rx_00a988d8* m_16; Nd_00a988d8 m_20; }; struct Gq_00a988d8 { int a; Nd_00a988d8 m_4; }; extern Gq_00a988d8 g_01538acc_; struct Cm_00a988d8 { int m_0, m_4, m_8; int z[13]; }; extern "C" void fn_00a843c4(int, Cm_00a988d8*);
extern "C" { static void __attribute__((noinline)) stub_00a97ef0(Tk_00a988d8*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a988d8(Sq_00a988d8* s, Cm_00a988d8* q) { int k = q->m_4; int v = q->m_8; for (Tk_00a988d8* t = nxt<Tk_00a988d8>(&s->m_20); t; t = nxt<Tk_00a988d8>(t)) { if (t->m_8 == k) { Cm_00a988d8 c; c.m_0 = 8; c.m_4 = v; fn_00a843c4(t->m_26, &c); t->m_85 = 1; } } }
// as ._Z10f_00a988d8P11Sq_00a988d8P11Cm_00a988d8 00a988d8
