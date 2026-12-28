// flags: -O2
#include "wkc2.h"
struct Pq { int a, b; Pq() {} Pq(const Pq& o) : a(o.a), b(o.b) {} }; struct En { int m_0; }; struct Tb { int m_0, m_4, m_8; }; extern "C" { extern Pq g_011bcfec_; }
static En* __attribute__((noinline)) stub_00a612f0(Tb*, u32) { En* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
Pq f(Tb* t) { Pq o; if (t) { int n = t->m_8; for (u32 i = 0; i != n; i++) { En* e = stub_00a612f0(t, i); if (!e->m_0) { if (++t->m_0 == 0) t->m_0 = 1; int k = t->m_0; e->m_0 = k; t->m_4++; o.b = k; o.a = i; return o; } } } return g_011bcfec_; }
// as ._Z1fP2Tb 00a61398
