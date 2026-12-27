#include "wkc2.h"
struct Cc { u32 v; char z[216]; u32 m_220; }; struct Rg { char z[48]; long long m_48; long long q; long long m_64; };
int f(Cc* c, Rg* r) { if (r->m_64 <= 0) return 0; if (r->m_64 >= (long long)c->m_220 * 0x7ffffffe) return 0x7fffffff; return (int)((r->m_64 + r->m_48 - 1) / c->m_220 - r->m_48 / c->m_220 + 1); }
// as ._Z1fP2CcP2Rg 00ab70b8
