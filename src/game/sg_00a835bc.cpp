#include "wkc2.h"
struct Pm_00a835bc { s8 b[6]; }; struct Pt_00a835bc { char z[56]; Pm_00a835bc m_56[16]; u32 m_152, m_156; }; struct Ev_00a835bc { int a, m_4, m_8, m_12; };
static inline int c0(int v) { int q = 0; if (v > -1) { q = v; if (v > 3) q = 3; } return q; }
static inline int c1(int v) { return v < 0 ? 0 : v; }
void f_00a835bc(Pt_00a835bc* p, const Ev_00a835bc* e) { int c = e->m_4; int k = e->m_8; int v = e->m_12; switch (k) { case 0: v = v > -1 ? (v > 3 ? 3 : v) : 0; break; case 1: v = c1(v); break; case 2: case 3: case 4: p->m_152 |= 1 << c; if (v == 127) v = -128; break; case 5: p->m_156 |= 1 << c; if (v == 127) v = -128; break; } p->m_56[c].b[k] = v; }
// as ._Z10f_00a835bcP11Pt_00a835bcPK11Ev_00a835bc 00a835bc
