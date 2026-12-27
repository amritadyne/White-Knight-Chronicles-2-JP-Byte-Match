#include "wkc2.h"
struct Yn { Yn* m_0; Yn* volatile m_4; int m_8; }; struct Rt { Yn* a; int b; }; struct Pl { int z; int m_4; int y; int m_12; int x; Yn* m_20; Yn* m_24; }; extern "C" { extern const Rt g_011bcff4_; }
static inline void ini(Yn* n) { n->m_4 = 0; n->m_0 = n; }
static inline void in2(Yn* n) { n->m_0 = n; n->m_4 = 0; n->m_8 = 0; }
static inline Yn* pop(Yn** h) { Yn* n = *h; if (n) { *h = n->m_4; if (n->m_4) n->m_4->m_0 = n->m_0; ini(n); } return n; }
static inline void push(Yn** h, Yn* n) { n->m_4 = *h; if (*h) { n->m_0 = (*h)->m_0; (*h)->m_0 = n; } *h = n; }
static inline void pus2(Yn** h, Yn* n) { if (h) { in2(n); push(h, n); } }
void f(Pl* p) { if (!p) return; Yn* n; while ((n = pop(&p->m_20))) { in2(n); push(&p->m_24, n); } p->m_4 = 0; }
// as ._Z1fP2Pl 00a61e00
