#include "wkc2.h"
struct Nd { int z; Nd* m_4; int y[2]; int m_16; }; struct Hd { Nd* m_0; }; extern "C" { extern Hd* g_014313c4_[]; }
static inline Nd* nx(Nd* n, Nd* h) { Nd* m = n->m_4; if (m == h) return 0; return m; }
Nd* f(int k) { Nd* n = g_014313c4_[0]->m_0; while (n) { if (n->m_16 == k) break; n = nx(n, g_014313c4_[0]->m_0); } return n; }
// as ._Z1fi 00a3eed0
