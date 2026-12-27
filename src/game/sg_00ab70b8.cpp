#include "wkc2.h"
struct Cc_00ab70b8 { u32 v; char z[216]; u32 m_220; }; struct Rg_00ab70b8 { char z[48]; long long m_48; long long q; long long m_64; };
#define UL(x) __builtin_expect(!!(x), 0)
#define LK(x) __builtin_expect(!!(x), 1)
int f_00ab70b8(Cc_00ab70b8* c, Rg_00ab70b8* r) { if (UL(r->m_64 <= 0)) return 0; if (UL(r->m_64 >= (long long)c->m_220 * 0x7ffffffe)) return 0x7fffffff; return (int)((r->m_64 + r->m_48 - 1) / c->m_220 - r->m_48 / c->m_220 + 1); }
// as ._Z10f_00ab70b8P11Cc_00ab70b8P11Rg_00ab70b8 00ab70b8
