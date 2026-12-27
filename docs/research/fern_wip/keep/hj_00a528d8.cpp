#include "wkc2.h"
struct Tt; struct Qk { u32 m_0; int m_4; int m_8; }; struct Tq { char z[12]; Qk* m_12; }; struct Cv { char z[120]; Tq* m_120; }; struct Gv { char z[32]; u32 (*m_32)(u32, int, int, int, void*, void*); char y[36]; u32 (*m_72)(u32, int, int, int, int, void*, int*); }; extern "C" { extern Gv* g_01531668_; }
static Cv* __attribute__((noinline)) stub_00a4957c(u32) { Cv* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a5265c(Tq*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(u32 h, void* a, void* b, void* x, void* y) { Cv* c = stub_00a4957c(h); if (c) { Tq* t = c->m_120; if (stub_00a5265c(t) == 1) { Qk* q = t->m_12; if (!q) return 3; if (!g_01531668_) return 7; u32 r = g_01531668_->m_32(q->m_0, q->m_8, 0, 0, a, x); if (r) return r; return g_01531668_->m_32(q->m_0, q->m_8, 1, 0, b, y); } } return 2; }
// as ._Z1fjPvS_S_S_ 00a528d8
