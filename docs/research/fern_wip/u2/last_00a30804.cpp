#include "wkc2.h"
struct Cn { char z[1068]; u32 m_1068; char x[20]; int m_1092; void* m_1096; void* m_1100; char w[136]; volatile int m_1240; int m_1244; };
struct Fp { void (*f)(void*); }; struct E3 { void* p; u32 id; int x; }; struct F3 { int z[14]; int (*m_56)(void*); int y[4]; void (*m_76)(void*, u16); }; extern "C" { extern F3* g_01531658_; void* memset(void*, int, u32); }
struct Z3 { u64 a; u32 b; };
void f(u16 id, Cn* c) { if (!c) return; if (c->m_1092 != 2) { if (g_01531658_ && g_01531658_->m_56(c)) g_01531658_->m_76(c, id); return; } c->m_1068 &= ~1; if (c->m_1240) { E3 v; __builtin_memset(&v, 0, 12); v.id = id; v.x = c->m_1244; v.p = c; (*(void (**)(void*))&c->m_1240)(&v); } }
// as ._Z1ftP2Cn 00a30804
