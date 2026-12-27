#include "wkc2.h"
struct Nd_00a7d23c { Nd_00a7d23c* m_0; Nd_00a7d23c* m_4; int m_8; };
template<class T_00a7d23c> static inline T_00a7d23c* nxt(Nd_00a7d23c* s) { Nd_00a7d23c* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00a7d23c*)n; }
struct Ns_00a7d23c : Nd_00a7d23c { int z[3]; int m_24; }; struct Gn_00a7d23c { int a; Nd_00a7d23c m_4; }; extern Gn_00a7d23c g_01534ab0_;
int f_00a7d23c(int* p) { int n = 0; for (Ns_00a7d23c* s = nxt<Ns_00a7d23c>(&g_01534ab0_.m_4); s; s = nxt<Ns_00a7d23c>(s), n++) { if (p) p[n] = s->m_24; } return n; }
// as ._Z10f_00a7d23cPi 00a7d23c
