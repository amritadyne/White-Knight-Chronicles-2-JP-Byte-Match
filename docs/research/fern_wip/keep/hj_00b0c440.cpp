#include "wkc2.h"
struct Pr { u32 a, b; }; struct Tx {  u32 m_0; u32 m_4, m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40; float m_44; u32 m_48; Pr m_52; }; extern "C" { int fn_00b2dde8(void*); extern u32 g_01366998_[]; extern u32 g_01366968_[]; }
static inline void z(Pr* p) { p->a = 0; p->b = 0; }
static inline void z2(Pr* p) { p->b = 0; p->a = 0; }
void f(Tx* p) { fn_00b2dde8(p); p->m_0 = (u32)g_01366968_; p->m_0 = (u32)g_01366998_; p->m_52.a = 0; p->m_52.b = 0; p->m_48 = 0; p->m_8 = 1; p->m_12 = 1; p->m_16 = 1; p->m_20 = 0; p->m_24 = 0; p->m_28 = 0; p->m_32 = 0; p->m_36 = 6; p->m_40 = 2; p->m_44 = -1.5f; }
// as ._Z1fP2Tx 00b0c440
