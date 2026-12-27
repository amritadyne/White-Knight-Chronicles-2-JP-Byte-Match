#include "wkc2.h"
struct Ax { u32 m_0; u32 z[1]; }; struct Cb { void (*f)(void*); }; struct Px { char z[1232]; void (*m_1232)(void*); u32 m_1236; }; struct Gx { char z[4236]; void (*m_4236)(void*); u32 m_4240; }; struct Oo { Px* m_0; int m_4; u32 m_8; }; extern "C" { extern Gx* g_014313c0_; }
void f(Oo* o) { if (o->m_0 && o->m_0->m_1232) { o->m_8 = o->m_0->m_1236; o->m_0->m_1232(o); } else if (g_014313c0_->m_4236) { o->m_8 = g_014313c0_->m_4240; g_014313c0_->m_4236(o); } }
// as ._Z1fP2Oo 00a2e644
