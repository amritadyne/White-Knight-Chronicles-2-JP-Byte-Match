#include "wkc2.h"
struct Bu { u16 z0[2]; u16 m_4, z6; Bu* m_8; Bu* m_12; Bu* m_16; };
void f(Bu* p, Bu* c) { if (p && c) { Bu** q = &p->m_16; while (*q) q = &(*q)->m_12; c->m_12 = 0; *q = c; c->m_8 = p; Bu* k = p; do { k->m_4 += c->m_4; k = k->m_8; } while (k); } }
// as ._Z1fP2BuS0_ 00a7b654
