#include "wkc2.h"
struct X9 { int z[6]; int m_24; int y[17]; };
u32 f(u32 m, u32 i, const X9* p) { u32 r = 32; for (; ({ const __typeof__((31)+0)& b_ = 31; (i) <= b_; }); i++) { u32 b = m & (1 << i); if (p[i].m_24 && b) { r = i; break; } } return r; }
// as ._Z1fjjPK2X9 00a5bacc
