#include "wkc2.h"
struct Cm_00a97cdc { int m_0, m_4; }; struct Sq_00a97cdc { int z[3]; int m_12; };
void f_00a97cdc(Sq_00a97cdc* s, Cm_00a97cdc* q) { int n = q->m_4 ? s->m_12 | 512 : s->m_12 & ~512; if (s->m_12 != n) s->m_12 = n; }
// as ._Z10f_00a97cdcP11Sq_00a97cdcP11Cm_00a97cdc 00a97cdc
