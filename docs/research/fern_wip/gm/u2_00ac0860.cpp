#include "wkc2.h"
struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
struct Nd { Nd* m_0; char z[124]; void* m_128; }; struct Lc { char z[300]; }; struct Da { char z[152]; char m_152[164]; Nd* m_316; char y[216]; char m_536[40]; Lc m_576[8]; }; extern "C" { void fn_00adeb80(void*); void fn_00adead4(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void* fn_00bc80a0(void*, int, u32); }
void f(Da* p) { fn_00adeb80(p->m_152); for (Nd* e = p->m_316; e; e = e->m_0) { if (e->m_128) g_0141c5d8_.m_8->v4(e->m_128, 0x10610200, 0, 0); e->m_128 = 0; } fn_00adfe40(p->m_536); fn_00bc80a0(p->m_576, 0, 2400); fn_00adfd88(p->m_536); fn_00adead4(p->m_152); }
// as ._Z1fP2Da 00ac0860
