#include "wkc2.h"
typedef long long s64; struct Cc_00ab6f58 { u32 v; char z[216]; u32 m_220; }; struct Rg_00ab6f58 { char z[8]; void* m_8; char y[36]; s64 m_48; s64 q; s64 m_64; }; struct Ot_00ab6f58 { void* m_0; s64 m_8; u32 m_16, m_20, m_24; };
static inline const s64& mn(const s64& a, const s64& b) { return a < b ? a : b; }
static inline const s64& mn2(const s64& a, const s64& b) { return b < a ? b : a; }
Ot_00ab6f58* f_00ab6f58(Cc_00ab6f58* c, Rg_00ab6f58* r, int i, Ot_00ab6f58* o) { o->m_0 = r->m_8; o->m_8 = 0; o->m_24 = o->m_20 = o->m_16 = 0; o->m_8 = (s64)c->m_220 * (int)(r->m_48 / c->m_220 + i); if (i == 0) o->m_16 = r->m_48 % c->m_220; o->m_20 = mn((u32)(c->m_220 - o->m_16), r->m_48 + r->m_64 - (o->m_8 + o->m_16)); return o; }
// as ._Z10f_00ab6f58P11Cc_00ab6f58P11Rg_00ab6f58iP11Ot_00ab6f58 00ab6f58
