#include "wkc2.h"
struct Nd_00a7d2c4 { Nd_00a7d2c4* m_0; Nd_00a7d2c4* m_4; int m_8; };
template<class T_00a7d2c4> static inline T_00a7d2c4* nxt(Nd_00a7d2c4* s) { Nd_00a7d2c4* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a7d2c4*)n; }
struct Ns_00a7d2c4 : Nd_00a7d2c4 { int z[3]; int m_24; }; struct Gn_00a7d2c4 { int a; Nd_00a7d2c4 m_4; }; extern Gn_00a7d2c4 g_01534ab0_;
int f_00a7d2c4(int* p) { int n = 0; for (Ns_00a7d2c4* s = nxt<Ns_00a7d2c4>(&g_01534ab0_.m_4); s; s = nxt<Ns_00a7d2c4>(s), n++) { if (p) p[n] = s->m_8; } return n; }
// as ._Z10f_00a7d2c4Pi 00a7d2c4
