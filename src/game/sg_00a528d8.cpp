#include "wkc2.h"
struct Tt_00a528d8; struct Qk_00a528d8 { u32 m_0; int m_4; u32 m_8; }; struct Tq_00a528d8 { char z[12]; Qk_00a528d8* m_12; }; struct Cv_00a528d8 { char z[120]; Tq_00a528d8* m_120; }; struct Gv_00a528d8 { char z[32]; u32 (*m_32)(u32, u32, int, int, void*, void*); char y[36]; u32 (*m_72)(u32, u32, int, int, int, void*, int*); }; extern "C" { extern Gv_00a528d8* g_01531668_; }
extern "C" Cv_00a528d8*  fn_00a4957c(u32);
extern "C" { static int __attribute__((noinline)) stub_00a5265c(Tq_00a528d8*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
u32 f_00a528d8(u32 h, void* a, void* b, void* x, void* y) { Cv_00a528d8* c = fn_00a4957c(h); if (c) { Tq_00a528d8* t = c->m_120; if (stub_00a5265c(t) == 1) { Qk_00a528d8* q = t->m_12; if (!q) return 3; if (!g_01531668_) return 7; u32 r = g_01531668_->m_32(q->m_0, q->m_8, 0, 0, a, x); if (r) return r; return g_01531668_->m_32(q->m_0, q->m_8, 1, 0, b, y); } } return 2; }
// as ._Z10f_00a528d8jPvS_S_S_ 00a528d8
