#include "wkc2.h"
struct Qq_00a3c840 { int m_0, m_4; void* m_8; int m_12; void* m_16; int m_20, m_24; };
extern "C" int  fn_00a40024(void**, void*);
u32 f_00a3c840(Qq_00a3c840* q, void* b, int n) { if (!q || !b) return 2; q->m_0 = 0; q->m_4 = 0; q->m_8 = 0; q->m_12 = 0; q->m_16 = 0; q->m_20 = 0; q->m_24 = 0; if (fn_00a40024(&q->m_16, b)) return 100; if (!q->m_16) return 100; q->m_8 = b; q->m_20 = n; q->m_0 = 0; q->m_4 = 0; q->m_12 = 0; q->m_24 = 0; return 0; }
// as ._Z10f_00a3c840P11Qq_00a3c840Pvi 00a3c840
