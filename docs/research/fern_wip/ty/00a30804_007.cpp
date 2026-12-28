// flags: -O2
#include "wkc2.h"
struct Cn { char z[1068]; u32 m_1068; char x[20]; int m_1092; void* m_1096; void* m_1100; char w[136]; int m_1240; int m_1244; };
struct Fp { void (*f)(void*); }; struct E3 { void* p; u32 id; int x; }; struct F3 { int z[14]; int (*m_56)(void*); int y[4]; void (*m_76)(void*, u16); }; extern "C" { extern F3* g_01531658_; void* memset(void*, int, u32); }
void f(u16 id, Cn* c) { u32 h__ = (u32)c; if (!((Cn*)h__)) return; if (((Cn*)h__)->m_1092 != 2) { if (g_01531658_ && g_01531658_->m_56(((Cn*)h__))) g_01531658_->m_76(((Cn*)h__), id); return; } c->m_1068 &= ~1; if (((Cn*)h__)->m_1240) { E3 v = { 0, 0, 0 }; v.id = id; (*(void (**)(void*))&((Cn*)h__)->m_1240)(&v); v.x = ((Cn*)h__)->m_1244; v.p = ((Cn*)h__); } }
// as ._Z1ftP2Cn 00a30804
