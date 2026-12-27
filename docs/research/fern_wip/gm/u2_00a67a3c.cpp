#include "wkc2.h"
struct St { int z[4]; int m_16; }; struct Xx { char z[24]; u32 m_24; char* m_28; u32 m_32; char m_36[4]; };
extern "C" { int fn_00a41278(St*, void*, u32); int fn_00a4163c(St*, u32*); }
void f(St* s, Xx** pp) { Xx* x = *pp; fn_00a41278(s, x, 21); fn_00a4163c(s, &x->m_32); fn_00a4163c(s, &x->m_24); if (s->m_16 == 2) x->m_28 = x->m_36; if (!x->m_24) { x->m_28 = 0; return; } fn_00a41278(s, x->m_28, x->m_24); }
// as ._Z1fP2StPP2Xx 00a67a3c
