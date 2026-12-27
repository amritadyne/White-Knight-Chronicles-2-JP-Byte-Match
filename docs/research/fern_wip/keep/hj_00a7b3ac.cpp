#include "wkc2.h"
struct Bu { u16 m_0; u8 m_2, m_3; short m_4, m_6; Bu* m_8; Bu* m_12; Bu* m_16; int m_20; };
static Bu* __attribute__((noinline)) stub_00a7b1f4(Bu*) { Bu* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Bu* f(Bu* p) { for (Bu* q = p->m_16; q; q = q->m_12) { if (q->m_2 != 0 && q->m_6 < q->m_4 && (u16)(p->m_0 - 768) <= 1) continue; if (q->m_6 >= q->m_4) continue; if (stub_00a7b1f4(q)) return q; if (q->m_16) { Bu* r = f(q); if (r) return r; } } return 0; }
// as ._Z1fP2Bu 00a7b3ac
