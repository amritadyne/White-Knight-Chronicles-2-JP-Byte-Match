#include "wkc2.h"
struct Cm { int m_0, m_4; }; struct Sq { int z[3]; int m_12; };
void f(Sq* s, Cm* q) { int n = q->m_4 ? s->m_12 | 512 : s->m_12 & ~512; if (s->m_12 != n) s->m_12 = n; }
// as ._Z1fP2SqP2Cm 00a97cdc
