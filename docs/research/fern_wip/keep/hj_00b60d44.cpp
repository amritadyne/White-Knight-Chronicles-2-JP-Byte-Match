#include "wkc2.h"
struct Pj { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; };
static inline u16 fi(Pj* p, u32* t, u32 k) { int c = p->m_50; for (u16 j = 0; j != c; j++) if (t[j] == k) return j; return c; }
void f(Pj* p, const u32* a, u16* o, int n) { if (n == 0) return; u32* t = (u32*)((char*)p + p->m_64 + p->m_16); for (int i = 0; i != n; i++) *o++ = fi(p, t, *a++); }
// as ._Z1fP2PjPKjPti 00b60d44
