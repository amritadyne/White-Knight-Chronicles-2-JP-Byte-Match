#include "wkc2.h"
typedef long long s64;
struct Nd_00a86414 { Nd_00a86414* m_0; Nd_00a86414* m_4; int m_8; };
template<class T_00a86414> static inline T_00a86414* nxt(Nd_00a86414* s) { Nd_00a86414* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a86414*)n; }
struct Vc_00a86414 : Nd_00a86414 { char z12[42]; signed char m_54; char z55; short m_56[27]; u8 m_110, m_111; char z112[284]; u8 m_396[4]; u8 m_400[4]; u8 m_404[4]; }; struct Cm_00a86414 { int m_0, m_4, m_8, m_12; int z[12]; }; struct Vg_00a86414 { char z[16]; char* m_16; char z20[4]; Nd_00a86414 m_24; char z36[20]; u8 m_56[16][6]; }; extern "C" void fn_00a8e368(int, int, int, int);
extern "C" { static void __attribute__((noinline)) stub_00a859ac(Vg_00a86414*, Cm_00a86414*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a86414(Vg_00a86414* g, Cm_00a86414* q) { int k = q->m_4; int i = q->m_8; int z = q->m_12; for (Vc_00a86414* v = nxt<Vc_00a86414>(&g->m_24); v; v = nxt<Vc_00a86414>(v)) { if (v->m_8 == k) { v->m_110 = i; v->m_111 = z; } } }
// as ._Z10f_00a86414P11Vg_00a86414P11Cm_00a86414 00a86414
