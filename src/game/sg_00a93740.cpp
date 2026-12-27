#include "wkc2.h"
struct Nd_00a93740 { Nd_00a93740* m_0; Nd_00a93740* m_4; int m_8; }; struct Sn_00a93740 : Nd_00a93740 { int m_12; }; struct G1_00a93740 { int a, b, c; Nd_00a93740 m_12; }; extern G1_00a93740 g_01538a80_;
static inline Sn_00a93740* nxt(Nd_00a93740* s) { Nd_00a93740* n = s->m_4; if (n->m_8 < 0) return 0; return (Sn_00a93740*)n; }
int f_00a93740(Sn_00a93740** o) { int n = 0; for (Sn_00a93740* s = nxt(&g_01538a80_.m_12); s; s = nxt(s)) { o[n] = s; n++; } return n; }
// as ._Z10f_00a93740PP11Sn_00a93740 00a93740
