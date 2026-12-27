#include "wkc2.h"
struct Pz { u16 m_0, m_2, m_4, m_6; }; struct Xz { u32 z[2]; u32 m_8; }; struct Qz { u16 m_0, m_2, m_4; u8 m_6, m_7; u32 m_8; }; extern "C" { int fn_00b895b0(u32); u32 fn_00b89588(u32); extern const u8 g_011be3a0_[]; }
void f(Pz* p, Xz* x, Qz* q) { q->m_7 = fn_00b895b0(x->m_8); u32 z = fn_00b89588(x->m_8); q->m_2 = 0; q->m_8 = z + p->m_6; q->m_6 = g_011be3a0_[p->m_2]; }
// as ._Z1fP2PzP2XzP2Qz 00b49c4c
