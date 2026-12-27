#include "wkc2.h"
struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };
static inline Nd* nx(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
static inline Nd* nz(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return n; }
template<class T> static inline T* nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return (T*)n; }
struct Dd : Nd { int z; };
int f(Nd* h, int* o) { int n = 0; for (Nd* s = nx(h); s; s = nx(s), n++) { if (o) o[n] = s->m_8; } return n; }
// as ._Z1fP2NdPi 00aa4b14
