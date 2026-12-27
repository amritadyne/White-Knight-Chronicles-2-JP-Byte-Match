#include "wkc2.h"
struct Qq { int z[5]; void* m_20; int m_24; };
static int __attribute__((noinline)) stub_00a3c3fc(Qq*, void*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 f(Qq* q, u32 p) { if (!q) return 2; if (!p && q->m_24) return 2; if (p && !q->m_20) return 201; return stub_00a3c3fc(q, (void*)p, q->m_20); }
// as ._Z1fP2Qqj 00a3c544
