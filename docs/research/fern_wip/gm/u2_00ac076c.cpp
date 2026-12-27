#include "wkc2.h"
struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
struct Sl { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; }; struct Da { char z[328]; char m_328[40]; char m_368[24]; u32 m_392; Sl m_396[3]; }; extern "C" { void fn_00ae00d0(void*, void*, s64); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfc28(void*); }
void f(Da* p) {  fn_00adfe40(p->m_328); for (int i = 0; i < 3; i++) { Sl& s_ = p->m_396[i]; Sl* s = &s_; if (s->m_0) g_0141c5d8_.m_8->v4(p->m_396[i].m_0, p->m_392 | 0x10640100, 0, 0); p->m_396[i].m_0 = 0; p->m_396[i].m_20 = 0; } fn_00adfd88(p->m_328); }
// as ._Z1fP2Da 00ac076c
