#include "wkc2.h"
struct Nd { int z; Nd* m_4; int y[2]; int m_16; }; struct Hd { Nd* m_0; }; extern "C" { extern Hd* g_014313c4_[]; }
Nd* f(int k) { Nd* h = g_014313c4_[0]->m_0; for (Nd* n = h; n; ) { if (n->m_16 == k) return n; n = n->m_4; if (n == h) n = 0; } return 0; }
// as ._Z1fi 00a3eed0
