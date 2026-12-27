#include "wkc2.h"
struct Bu { u16 m_0; u8 m_2, m_3; short m_4, m_6; u32 m_8; u32 m_12; u32 m_16; int m_20; };
Bu* f(Bu* p) { if (p->m_0 == 0x300) return p; Bu* q = (Bu*)p->m_16; while (q) { Bu* r = f(q); if (r != 0) return r; q = (Bu*)q->m_12; } return 0; }
// as ._Z1fP2Bu 00a7b280
