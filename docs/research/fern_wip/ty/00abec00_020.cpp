// flags: -O2
#include "wkc2.h"
struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
struct Da { char z[392]; u32 m_392; }; extern "C" void fn_00adea8c(const char*, ...);
void* f(Da* p, void* o, u32 n) { if (o) g_0141c5d8_.m_8->v4(o, p->m_392 | 0x10640100, 0, 0); void* r = g_0141c5d8_.m_8->v0(n, p->m_392 | 0x10640100, 0, 0); u32 h__ = (u32)r; if (((void*)h__) && ((u32)((void*)h__) & ((1 << p->m_392) - 1))) { fn_00adea8c("fios dearchiver: allocator did not return a buffer"); g_0141c5d8_.m_8->v4(((void*)h__), p->m_392 | 0x10640100, 0, 0); r = 0; } return ((void*)h__); }
// as ._Z1fP2DaPvj 00abec00
