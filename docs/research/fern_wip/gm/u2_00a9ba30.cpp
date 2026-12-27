#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Iv { char z[16]; Iv* m_16; short m_18_; }; struct Rx { char z[18]; short m_18; }; struct Tk : Nd { char z12[14]; short m_26; char z28[57]; u8 m_85; }; struct Sx { Rx* z; }; struct Rh { char z[16]; Rx* m_16; }; struct Sq : Nd { int m_12; Rx* m_16; Nd m_20; }; struct Gq { int a; Nd m_4; }; extern Gq g_01538acc_; struct Cm { int m_0, m_4, m_8; int z[13]; }; extern "C" void fn_00a843c4(int, Cm*);
static void __attribute__((noinline)) stub_00a97ef0(Tk*) { __asm__ volatile ("" : : : "memory"); }
void f(Sq* s, Cm* q) { int v = q->m_4; int n = v ? s->m_12 | 4 : s->m_12 & ~4; if (s->m_12 != n) { s->m_12 = n; for (Tk* t = nxt<Tk>(&s->m_20); t; t = nxt<Tk>(t)) { Cm c; c.m_0 = 21; c.m_4 = v; fn_00a843c4(t->m_26, &c); } } }
// as ._Z1fP2SqP2Cm 00a9ba30
