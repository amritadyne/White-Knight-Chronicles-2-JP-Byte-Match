#include "wkc2.h"
typedef long long s64;
struct Nd_00a8646c { Nd_00a8646c* m_0; Nd_00a8646c* m_4; int m_8; };
template<class T_00a8646c> static inline T_00a8646c* nxt(Nd_00a8646c* s) { Nd_00a8646c* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a8646c*)n; }
struct Vc_00a8646c : Nd_00a8646c { char z12[42]; signed char m_54; char z55; short m_56[27]; u8 m_110, m_111; char z112[284]; u8 m_396[4]; u8 m_400[4]; u8 m_404[4]; }; struct Cm_00a8646c { int m_0, m_4, m_8, m_12; int z[12]; }; struct Vg_00a8646c { char z[16]; char* m_16; char z20[4]; Nd_00a8646c m_24; char z36[20]; u8 m_56[16][6]; }; extern "C" void fn_00a8e368(int, int, int, int);
extern "C" { static void __attribute__((noinline)) stub_00a859ac(Vg_00a8646c*, Cm_00a8646c*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a8646c(Vg_00a8646c* g, Cm_00a8646c* q) { int k = q->m_4; int i = q->m_8; int z = q->m_12; for (Vc_00a8646c* v = nxt<Vc_00a8646c>(&g->m_24); v; v = nxt<Vc_00a8646c>(v)) { if (v->m_8 == k) { for (int j = 0; j < v->m_54; j++) { if (v->m_56[j] >= 0) fn_00a8e368(v->m_56[j], 7, i, z); } } } }
// as ._Z10f_00a8646cP11Vg_00a8646cP11Cm_00a8646c 00a8646c
