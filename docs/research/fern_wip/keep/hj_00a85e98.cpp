#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Vc : Nd { char z12[42]; signed char m_54; char z55; short m_56[27]; u8 m_110, m_111; char z112[284]; u8 m_396[4]; u8 m_400[4]; u8 m_404[4]; }; struct Cm { int m_0, m_4, m_8, m_12; int z[12]; }; struct Tz { char z[320]; short m_320[64]; }; struct Vg { char z[16]; struct Tz* m_16; char z20[4]; Nd m_24; char z36[20]; u8 m_56[16][6]; }; extern "C" void fn_00a8e368(int, int, int, int);
static void __attribute__((noinline)) stub_00a859ac(Vg*, Cm*) { __asm__ volatile ("" : : : "memory"); }
void f(Vg* s, Cm* q) { Cm c; int i = q->m_4 >> 24; c.m_0 = 0; c.m_4 = q->m_4; c.m_8 = s->m_16->m_320[s->m_56[i][0]]; c.m_12 = s->m_56[i][1]; c.z[0] = q->m_8; c.z[1] = q->m_12; stub_00a859ac(s, &c); }
// as ._Z1fP2VgP2Cm 00a85e98
