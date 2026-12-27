#include "wkc2.h"
struct Sl { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; }; struct Da { char z[328]; char m_328[40]; char m_368[28]; Sl m_396[2]; }; extern "C" void fn_00ae00d0(void*, void*, s64);
struct Fn { };
static inline Sl* fnd(Da* p, int k, int a, int b, int c, int d) { for (int i = 0; i < 2; i++) { if (p->m_396[i].m_0 && p->m_396[i].m_4 == a && p->m_396[i].m_20 == b && p->m_396[i].m_24 == c && p->m_396[i].m_28 == d && p->m_396[i].m_16 == k) return &p->m_396[i]; } return 0; }
static inline int fni(Da* p, int k, int a, int b, int c, int d) { for (int i = 0; i < 2; i++) { if (p->m_396[i].m_0 && p->m_396[i].m_4 == a && p->m_396[i].m_20 == b && p->m_396[i].m_24 == c && p->m_396[i].m_28 == d && p->m_396[i].m_16 == k) return i; } return -1; }
void* f(Da* p, int k, int a, int b, int c, int d) { for (;;) { int i = fni(p, k, a, b, c, d); if (i < 0) return 0; Sl* e = &p->m_396[i]; if (e->m_12 == 0) { e->m_8++; return e->m_0; } fn_00ae00d0(p->m_368, p->m_328, 0); } }
// as ._Z1fP2Daiiiii 00abf6c4
