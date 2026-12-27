#include "wkc2.h"
struct Fr { u32 m_0; float m_4, m_8; };
void f(Fr* q, u32 t) { if (t) { q->m_4 = (float)q->m_0 / ((float)t / 1000.0f); } else q->m_4 = 0; if (q->m_8 < q->m_4) q->m_8 = q->m_4; q->m_0 = 0; }
// as ._Z1fP2Frj 00a3cd80
