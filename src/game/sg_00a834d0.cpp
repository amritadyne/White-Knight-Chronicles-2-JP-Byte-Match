#include "wkc2.h"
typedef long long s64;
struct Nd_00a834d0 { Nd_00a834d0* m_0; Nd_00a834d0* m_4; int m_8; };
template<class T_00a834d0> static inline T_00a834d0* nxt(Nd_00a834d0* s) { Nd_00a834d0* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a834d0*)n; }
static inline void ins(Nd_00a834d0* s, Nd_00a834d0* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
struct Pt_00a834d0 : Nd_00a834d0 { int m_12; char z16[148]; int m_164; s64 m_168; char z176[16]; }; struct Gp_00a834d0 { char z[36]; Pt_00a834d0* m_36; int m_40; char z44[24]; Nd_00a834d0 m_68; }; Gp_00a834d0 g_01534c14_; extern int g_0141b690_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Q8_00a834d0 : Nd_00a834d0 { int z; void* m_16; short m_20, m_22; };
static inline void unl(Nd_00a834d0* s) { if (s != s->m_0) { s->m_0->m_4 = s->m_4; s->m_4->m_0 = s->m_0; s->m_4 = s; s->m_0 = s; } }
extern "C" { static void __attribute__((noinline)) stub_00a83318(void*, int, int) { __asm__ volatile ("" : : : "memory"); } }
void f_00a834d0(Q8_00a834d0* s) { if (s->m_16) stub_00a83318(s->m_16, s->m_20, s->m_22); unl(s); ins(s, &g_01534c14_.m_68); }
// as ._Z10f_00a834d0P11Q8_00a834d0 00a834d0
