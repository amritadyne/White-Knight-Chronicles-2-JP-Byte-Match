#include "wkc2.h"
struct Sl_00ac0974 { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; }; struct Da_00ac0974 { char z[328]; char m_328[40]; char m_368[24]; u32 m_392; Sl_00ac0974 m_396[3]; }; extern "C" { void fn_00ae00d0(void*, void*, s64); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfc28(void*); }
void f_00ac0974(Da_00ac0974* p, int a) { fn_00adfe40(p->m_328); for (int i = 0; i < 3; i++) if (p->m_396[i].m_20 == a) p->m_396[i].m_20 = 0; fn_00adfd88(p->m_328); }
// as ._Z10f_00ac0974P11Da_00ac0974i 00ac0974
