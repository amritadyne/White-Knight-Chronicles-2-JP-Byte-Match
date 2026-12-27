#include "wkc2.h"
struct Bu_00a7b654 { u16 z0[2]; u16 m_4, z6; Bu_00a7b654* m_8; Bu_00a7b654* m_12; Bu_00a7b654* m_16; };
void f_00a7b654(Bu_00a7b654* p, Bu_00a7b654* c) { if (p && c) { Bu_00a7b654** q = &p->m_16; while (*q) q = &(*q)->m_12; c->m_12 = 0; *q = c; c->m_8 = p; Bu_00a7b654* k = p; do { k->m_4 += c->m_4; k = k->m_8; } while (k); } }
// as ._Z10f_00a7b654P11Bu_00a7b654S0_ 00a7b654
