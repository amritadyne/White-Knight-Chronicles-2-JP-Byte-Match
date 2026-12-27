#include "wkc2.h"
struct Vc { int a, b, c; }; struct Nd { int a, b; }; struct Fx { int m_0, m_4, m_8, m_12; Nd m_16, m_24; Vc m_32; Nd m_44, m_52, m_60, m_68, m_76; Vc m_84, m_96, m_108; Nd m_120; };
static inline void n(Nd* q) { q->b = 0; q->a = 0; }
static inline void v(Vc* q) { q->c = 0; q->b = 0; q->a = 0; }
static inline void n2(Nd* q) { q->a = 0; q->b = 0; }
static inline void v2(Vc* q) { q->a = 0; q->b = 0; q->c = 0; }
void f(Fx* p) { n2(&p->m_16); n2(&p->m_24); v2(&p->m_32); n2(&p->m_44); n2(&p->m_52); n2(&p->m_60); n2(&p->m_68); n2(&p->m_76); v2(&p->m_84); v2(&p->m_96); v2(&p->m_108); n2(&p->m_120); p->m_8 = 0; p->m_4 = 0; p->m_12 = 0; p->m_0 = 0;  }
// as ._Z1fP2Fx 00af7d1c
