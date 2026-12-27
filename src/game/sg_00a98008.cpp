#include "wkc2.h"
typedef long long s64;
struct Nd_00a98008 { Nd_00a98008* m_0; Nd_00a98008* m_4; int m_8; int m_12; };
static inline Nd_00a98008* nx(Nd_00a98008* s) { Nd_00a98008* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
static inline void ini(Nd_00a98008* s) { s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Sq_00a98008 : Nd_00a98008 { void* m_16; Nd_00a98008 m_20; int m_36, m_40, m_44; }; struct Tk_00a98008 : Nd_00a98008 { char z16[8]; short m_24, m_26, m_28; char z30[34]; int m_64, m_68, m_72, m_76; char z80[5]; u8 m_85; }; struct Gq_00a98008 { int z0; Nd_00a98008 m_4; Nd_00a98008 m_20; Sq_00a98008* m_36; int m_40; Nd_00a98008 m_44; int z60, z64, m_68; }; extern Gq_00a98008 g_01538acc_; extern "C" { void fn_00a7a920(int); void fn_00a844d4(int); void fn_00a94c20(int); }
extern "C" { static void __attribute__((noinline)) stub_00a97ef0(Tk_00a98008*) { __asm__ volatile ("" : : : "memory"); } }
void f_00a98008(Sq_00a98008* s, int k) { Tk_00a98008* n; for (Tk_00a98008* t = (Tk_00a98008*)nx(&s->m_20); t; t = n) { n = (Tk_00a98008*)nx(t); if (t->m_8 == k) stub_00a97ef0(t); } }
// as ._Z10f_00a98008P11Sq_00a98008i 00a98008
