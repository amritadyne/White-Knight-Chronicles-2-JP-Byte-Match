#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Pl { u32 m_0; int m_4; u32 m_8; int m_12; char* m_16; Nd* m_20; Nd* m_24; }; struct Hh { Nd* a; int b; }; extern "C" void* fn_00bc80a0(void*, int, u32);
static inline void rm(Nd** l, Nd* n) { if (*l) { if (n->m_4) n->m_4->m_0 = n->m_0; if (*l == n) *l = n->m_4; else n->m_0->m_4 = n->m_4; } }
static inline void ps(Nd** l, Nd* n) { n->m_4 = *l; if (*l) { n->m_0 = (*l)->m_0; (*l)->m_0 = n; } *l = n; }
static inline void ps2(Nd** l, Nd* n) { n->m_4 = 0; n->m_0 = n; n->m_4 = *l; if (n->m_4) { n->m_0 = n->m_4->m_0; n->m_4->m_0 = n; } *l = n; }
void f(Pl* p, Hh k) { Nd* n = k.a; if (p && n && n->m_8 == k.b) { rm(&p->m_20, n); p->m_4--; fn_00bc80a0(n, 0, p->m_0 + 12); n->m_8 = 0; ps2(&p->m_24, n); } }
// as ._Z1fP2Pl2Hh 00a61ec4
