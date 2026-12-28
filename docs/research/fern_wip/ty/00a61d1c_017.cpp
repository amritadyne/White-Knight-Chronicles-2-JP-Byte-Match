// flags: -O2
#include "wkc2.h"
struct Yn { int m_0; Yn* m_4; float* m_8; }; struct Rt { void* a; int b; }; struct Pl { int z; void* m_4; void* y; u32 m_12; float* x; void* m_20; Yn* m_24; }; extern "C" { extern const Rt g_011bcff4_; }
static inline void ini(Yn*& n) { n->m_4 = 0; n->m_0 = n; }
static inline void in2(Yn* n) { n->m_0 = n; n->m_8 = 0; n->m_4 = 0; }
static inline Yn* pop(Yn** h) { Yn* n = *h; if (n) { *h = n->m_4; if (n->m_4) n->m_4->m_0 = n->m_0; ini(n); } return n; }
static inline void push(Yn** h, Yn* n) { n->m_4 = *h; if (*h) { n->m_0 = (*h)->m_0; (*h)->m_0 = n; } *h = n; }
static inline void pus2(Yn** h, Yn* n) { if (h) { in2(n); push(h, n); } }
Rt f(Pl* p) { Yn* n = pop(&p->m_24); if (!n) return g_011bcff4_; pus2(&p->m_20, n); p->m_12++; p->m_4++; if (p->m_12 == 0) p->m_12 = 1; n->m_8 = p->m_12; Rt r; r.b = n->m_8; r.a = n; return r; }
// as ._Z1fP2Pl 00a61d1c
