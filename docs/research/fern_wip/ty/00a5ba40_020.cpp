// flags: -O2
#include "wkc2.h"
struct Tk { u32 m_0; int z[5]; int m_24; int y[16]; const char* m_92; };
bool f(const Tk* p) { if (!p || !p->m_92) return false; const char* e = p->m_92 + 3072; if ((const char*)p->m_92 > p || (const char*)p > e) return false; if (!p->m_24) return false; bool bad = true; if (p->m_0 <= 2) bad = false; return !bad; }
// as ._Z1fPK2Tk 00a5ba40
