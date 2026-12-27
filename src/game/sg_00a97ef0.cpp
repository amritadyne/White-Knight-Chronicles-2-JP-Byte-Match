#include "wkc2.h"
typedef long long s64;
struct Nd_00a97ef0 { Nd_00a97ef0* m_0; Nd_00a97ef0* m_4; int m_8; int m_12; };
static inline Nd_00a97ef0* nx(Nd_00a97ef0* s) { Nd_00a97ef0* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
static inline void ini(Nd_00a97ef0* s) { s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Sq_00a97ef0 : Nd_00a97ef0 { void* m_16; Nd_00a97ef0 m_20; int m_36, m_40, m_44; }; struct Tk_00a97ef0 : Nd_00a97ef0 { char z16[8]; short m_24, m_26, m_28; char z30[34]; int m_64, m_68, m_72, m_76; char z80[5]; u8 m_85; }; struct Gq_00a97ef0 { int z0; Nd_00a97ef0 m_4; Nd_00a97ef0 m_20; Sq_00a97ef0* m_36; int m_40; Nd_00a97ef0 m_44; int z60, z64, m_68; }; Gq_00a97ef0 g_01538acc_; extern "C" { void fn_00a7a920(int); void fn_00a844d4(int); void fn_00a94c20(int); }
static inline void unl(Nd_00a97ef0* s) { Nd_00a97ef0* p = s->m_0; if (s != p) { p->m_4 = s->m_4; s->m_4->m_0 = p; s->m_4 = s; s->m_0 = s; } }
static inline void ins(Nd_00a97ef0* s, Nd_00a97ef0* n) { s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }
void f_00a97ef0(Tk_00a97ef0* t) { if (g_01538acc_.m_68) { t->m_85 = 1; return; } if (t->m_28 >= 0) fn_00a7a920(t->m_28); if (t->m_26 >= 0) fn_00a844d4(t->m_26); if (t->m_24 >= 0) fn_00a94c20(t->m_24); t->m_12 = 0; unl(t); ins(t, &g_01538acc_.m_44); }
// as ._Z10f_00a97ef0P11Tk_00a97ef0 00a97ef0
