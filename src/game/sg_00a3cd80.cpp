#include "wkc2.h"
struct Fr_00a3cd80 { u32 m_0; float m_4, m_8; };
void f_00a3cd80(Fr_00a3cd80* q, u32 t) { if (t) { q->m_4 = (float)q->m_0 / ((float)t / 1000.0f); } else q->m_4 = 0; if (q->m_8 < q->m_4) q->m_8 = q->m_4; q->m_0 = 0; }
// as ._Z10f_00a3cd80P11Fr_00a3cd80j 00a3cd80
