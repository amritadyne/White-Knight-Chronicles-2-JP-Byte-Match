#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };
void f(Nd* h, char* a, int n, int z) { for (int i = 0; i < n; i++) { Nd* p = (Nd*)a; p->m_0 = p; p->m_4 = p; p->m_12 = 0; p->m_8 = i; p->m_0 = h; p->m_4 = h->m_4; p->m_0->m_4 = p; p->m_4->m_0 = p; a += z; } }
// as ._Z1fP2NdPcii 00aa4abc
