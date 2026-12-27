#include "wkc2.h"
struct Nd_00aa4abc { Nd_00aa4abc* m_0; Nd_00aa4abc* m_4; int m_8; int m_12; };
void f_00aa4abc(Nd_00aa4abc* h, char* a, int n, int z) { for (int i = 0; i < n; i++) { Nd_00aa4abc* p = (Nd_00aa4abc*)a; p->m_0 = p; p->m_4 = p; p->m_12 = 0; p->m_8 = i; p->m_0 = h; p->m_4 = h->m_4; p->m_0->m_4 = p; p->m_4->m_0 = p; a += z; } }
// as ._Z10f_00aa4abcP11Nd_00aa4abcPcii 00aa4abc
