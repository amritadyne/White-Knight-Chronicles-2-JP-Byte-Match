#include "wkc2.h"
struct Sl_00abf6c4 { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; }; struct Da_00abf6c4 { char z[328]; char m_328[40]; char m_368[24]; u32 m_392; Sl_00abf6c4 m_396[3]; }; extern "C" { void fn_00ae00d0(void*, void*, s64); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfc28(void*); }
void* f_00abf6c4(Da_00abf6c4* p, u8 k, int a, int b, int c, int d) { for (int i = 0; i < 3; i++) {  if (p->m_396[i].m_0 && p->m_396[i].m_4 == a && p->m_396[i].m_20 == b && p->m_396[i].m_24 == c && p->m_396[i].m_28 == d && p->m_396[i].m_16 == k) { if (p->m_396[i].m_12) { fn_00ae00d0(p->m_368, p->m_328, 0); i = -1; continue; } p->m_396[i].m_8++; return p->m_396[i].m_0; } } return 0; }
// as ._Z10f_00abf6c4P11Da_00abf6c4hiiii 00abf6c4
