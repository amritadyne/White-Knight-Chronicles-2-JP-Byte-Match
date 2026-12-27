#include "wkc2.h"
struct Cu { u32 z[2]; u32* m_8; }; struct Cx { char z[592]; u32 a[16]; u32 c[16]; char y[11216]; u32 m_11936; };
static inline void pu(Cu* k, u32 r, u32 v) { u32* p = k->m_8; k->m_8 = p + 2; p[0] = r | 0x40000; p[1] = v; }
static inline void pv(Cu* k, u32 r, u32 v) { u32* p = k->m_8; p[0] = r | 0x40000; p[1] = v; k->m_8 = p + 2; }
void f(Cx* t, Cu* k) { u32 m = t->m_11936; for (u32 i = 0; i < 16; i++) { u32 b = m & 1; m >>= 1; if (t->a[i] == 0 || !b) if (t->c[i] == 0) { t->c[i] = 1; pv(k, 5952 + i * 4, 2); pv(k, 5760 + i * 4, 0); } } }
// as ._Z1fP2CxP2Cu 00b41084
