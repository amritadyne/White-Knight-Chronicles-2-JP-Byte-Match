#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; };
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Ns : Nd { int z[3]; int m_24; }; struct Gn { int a; Nd m_4; }; extern Gn g_01534ab0_;
int f(int* p) { int n = 0; for (Ns* s = nxt<Ns>(&g_01534ab0_.m_4); s; s = nxt<Ns>(s), n++) { if (p) p[n] = s->m_24; } return n; }
// as ._Z1fPi 00a7d23c
