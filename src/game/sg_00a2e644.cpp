#include "wkc2.h"
struct Ax_00a2e644 { u32 m_0; u32 z[1]; }; struct Cb_00a2e644 { void (*f)(void*); }; struct Px_00a2e644 { char z[1232]; void (*m_1232)(void*); u32 m_1236; }; struct Gx_00a2e644 { char z[4236]; void (*m_4236)(void*); u32 m_4240; }; struct Oo_00a2e644 { Px_00a2e644* m_0; int m_4; u32 m_8; }; extern "C" { extern Gx_00a2e644* g_014313c0_; }
void f_00a2e644(Oo_00a2e644* o) { if (o->m_0 && o->m_0->m_1232) { o->m_8 = o->m_0->m_1236; o->m_0->m_1232(o); } else if (g_014313c0_->m_4236) { o->m_8 = g_014313c0_->m_4240; g_014313c0_->m_4236(o); } }
// as ._Z10f_00a2e644P11Oo_00a2e644 00a2e644
