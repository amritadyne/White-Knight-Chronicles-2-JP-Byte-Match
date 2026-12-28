// flags: -O2
#include "wkc2.h"
struct Sl { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; }; struct Da { char z[328]; char m_328[40]; char m_368[24]; u32 m_392; Sl m_396[3]; }; extern "C" { void fn_00ae00d0(void*, void*, s64); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfc28(void*); }
void f(Da* p, void* q, u8 k) { u32 h__ = (u32)p; if (!q) return; fn_00adfe40(p->m_328); for (int i = 0; i < 3; i++) { if (p->m_396[i].m_0 == q) { if (p->m_396[i].m_12) p->m_396[i].m_12--; else p->m_396[i].m_8--; if (!k) p->m_396[i].m_20 = 0; fn_00adfc28(((Da*)h__)->m_368); break; } } fn_00adfd88(((Da*)h__)->m_328); }
// as ._Z1fP2DaPvh 00ac0a48
