#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_00a2e6f8(u32) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } }
struct Gv_00a2f470 { char z[76]; u32 (*m_76)(u32, int*, int*, int*, int*); }; struct Gw_00a2f470 { char z[28]; u32 (*m_28)(u32, int*, int*, int*, int*); }; extern "C" { extern Gv_00a2f470* g_01531654_; extern Gw_00a2f470* g_01531664_; } struct Cx_00a2f470 { char z[1092]; int m_1092; u32 m_1096; u32 m_1100; };
u32 f_00a2f470(Cx_00a2f470* x, int* a, int* b, int* c, int* d) { int p, q, s, t; if (!x) return 3; if (x->m_1092 == 2) { u32 r = stub_00a2e6f8(g_01531664_->m_28(x->m_1100, &p, &q, &s, &t)); if (r) return r; } else { u32 r = stub_00a2e6f8(g_01531654_->m_76(x->m_1096, &p, &q, &s, &t)); if (r) return r; } if (a) *a = p; if (b) *b = q; if (c) *c = s; if (d) *d = t; return 0; }
// as ._Z10f_00a2f470P11Cx_00a2f470PiS1_S1_S1_ 00a2f470
