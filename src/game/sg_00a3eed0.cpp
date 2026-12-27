#include "wkc2.h"
struct Nd_00a3eed0 { int z; Nd_00a3eed0* m_4; int y[2]; int m_16; }; struct Hd_00a3eed0 { Nd_00a3eed0* m_0; }; extern "C" { extern Hd_00a3eed0* g_014313c4_[]; }
static inline Nd_00a3eed0* nx(Nd_00a3eed0* n, Nd_00a3eed0* h) { Nd_00a3eed0* m = n->m_4; if (m == h) return 0; return m; }
Nd_00a3eed0* f_00a3eed0(int k) { Nd_00a3eed0* n = g_014313c4_[0]->m_0; while (n) { if (n->m_16 == k) break; n = nx(n, g_014313c4_[0]->m_0); } return n; }
// as ._Z10f_00a3eed0i 00a3eed0
