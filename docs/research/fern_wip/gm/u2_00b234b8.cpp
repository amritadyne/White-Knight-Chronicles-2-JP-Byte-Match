#include "wkc2.h"
struct Bu { void* m_0; u32 m_4; }; extern "C" { void* fn_00b2e4dc(u32, int); void* fn_00bc8580(void*, const void*, unsigned long); }
void f(Bu* p, const void* s, u32 n) { if (!s || !n) return; if (n < 16) n = 16; void* q = fn_00b2e4dc(n, 16); p->m_4 = n; p->m_0 = q; fn_00bc8580(q, s, n); }
// as ._Z1fP2BuPKvj 00b234b8
