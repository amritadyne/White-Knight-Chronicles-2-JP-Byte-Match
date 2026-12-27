#include "wkc2.h"
struct Qq { int m_0, m_4; void* m_8; int m_12; void* m_16; int m_20, m_24; };
static int __attribute__((noinline)) stub_00a40024(void**, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Qq* q, void* b, int n) { if (!q || !b) return 2; q->m_0 = 0; q->m_4 = 0; q->m_8 = 0; q->m_12 = 0; q->m_16 = 0; q->m_20 = 0; q->m_24 = 0; if (stub_00a40024(&q->m_16, b)) return 100; if (!q->m_16) return 100; q->m_8 = b; q->m_20 = n; q->m_0 = 0; q->m_4 = 0; q->m_12 = 0; q->m_24 = 0; return 0; }
// as ._Z1fP2QqPvi 00a3c840
