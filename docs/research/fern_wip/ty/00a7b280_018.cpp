// flags: -O2
#include "wkc2.h"
struct N { u16 m_0; u32 z[2]; N* m_12; N* m_16; }; extern "C" N* fn_00a7b280(N* p) { if (p->m_0 != 0x300) return p->m_16; for (N* q = (N*)p->m_16; q; q = (N*)q->m_12) { N* r = fn_00a7b280(q); if (r) return r; } return 0; }
