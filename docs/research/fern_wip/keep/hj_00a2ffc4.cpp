#include "wkc2.h"
struct Cx { char z[1028]; int m_1028; char y[60]; int m_1092; };
struct Gv; struct Nd { char z[12]; int m_12, m_16; char y[48]; Gv** m_68; }; struct Gv { char z[36]; Nd* (*m_36)(int); char y[180]; void (*m_220)(u32, int); char x[24]; u32 m_248; char w[32]; int m_284; }; extern "C" { extern Gv* g_01531660_; }
void f(u16 id, int on, u32 c) { if (((Cx*)c)->m_1092 != 2) return; Gv* g = g_01531660_; if (!g || !on || !g->m_284) return; g->m_220(c, id); for (int i = 0; (u32)i < g_01531660_->m_248; i++) { Nd* n = g_01531660_->m_36(i); if (n && (n->m_16 == ((Cx*)c)->m_1028 || n->m_12 == ((Cx*)c)->m_1028)) n->m_68[id] = 0; } }
// as ._Z1ftij 00a2ffc4
