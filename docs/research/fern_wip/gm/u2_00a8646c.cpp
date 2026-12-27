#include "wkc2.h"
typedef long long s64;
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Vc : Nd { char z12[42]; signed char m_54; char z55; short m_56[27]; u8 m_110, m_111; char z112[284]; u8 m_396[4]; u8 m_400[4]; u8 m_404[4]; }; struct Cm { int m_0, m_4, m_8, m_12; int z[12]; }; struct Vg { char z[16]; char* m_16; char z20[4]; Nd m_24; char z36[20]; u8 m_56[16][6]; }; extern "C" void fn_00a8e368(int, int, int, int);
static void __attribute__((noinline)) stub_00a859ac(Vg*, Cm*) { __asm__ volatile ("" : : : "memory"); }
void f(Vg* g, Cm* q) { int k = q->m_4; int i = q->m_8; int z = q->m_12; for (Vc* v = nxt<Vc>(&g->m_24); v; v = nxt<Vc>(v)) { if (v->m_8 == k) { for (int j = 0; j < v->m_54; j++) { if (v->m_56[j] >= 0) fn_00a8e368(v->m_56[j], 7, i, z); } } } }
// as ._Z1fP2VgP2Cm 00a8646c
