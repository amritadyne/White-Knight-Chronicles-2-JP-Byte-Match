#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Sn : Nd { int m_12; }; struct G1 { int a, b, c; Nd m_12; }; extern G1 g_01538a80_;
static inline Sn* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (Sn*)n; }
int f(Sn** o) { int n = 0; for (Sn* s = nxt(&g_01538a80_.m_12); s; s = nxt(s)) { o[n] = s; n++; } return n; }
// as ._Z1fPP2Sn 00a93740
