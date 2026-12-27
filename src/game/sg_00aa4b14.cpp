#include "wkc2.h"
struct Nd_00aa4b14 { Nd_00aa4b14* m_0; Nd_00aa4b14* m_4; int m_8; int m_12; };
static inline Nd_00aa4b14* nx(Nd_00aa4b14* s) { Nd_00aa4b14* n = s->m_4; if (n->m_8 < 0) n = 0; return n; }
static inline Nd_00aa4b14* nz(Nd_00aa4b14* s) { Nd_00aa4b14* n = s->m_4; if (n->m_8 < 0) return 0; return n; }
template<class T_00aa4b14> static inline T_00aa4b14* nxt(Nd_00aa4b14* s) { Nd_00aa4b14* n = s->m_4; if (n->m_8 < 0) return 0; return (T_00aa4b14*)n; }
struct Dd_00aa4b14 : Nd_00aa4b14 { int z; };
int f_00aa4b14(Nd_00aa4b14* h, int* o) { int n = 0; for (Nd_00aa4b14* s = nx(h); s; s = nx(s), n++) { if (o) o[n] = s->m_8; } return n; }
// as ._Z10f_00aa4b14P11Nd_00aa4b14Pi 00aa4b14
