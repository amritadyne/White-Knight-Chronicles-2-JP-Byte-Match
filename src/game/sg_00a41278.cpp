#include "wkc2.h"
struct St_00a41278 { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };
#define ER(x) { s->m_24 = x; return 0; }
extern "C" { void fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }
u32 f_00a41278(St_00a41278* s, void* d, u32 n) { if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= (u32)s->m_12) ER(2) if (!s->m_12) ER(2) else if (!d) ER(2) if (s->m_8 - (u32)s->m_12 < n) ER(8) else { if (s->m_16 == 1) fn_00bc8580((void*)s->m_12, d, n); else if (s->m_16 == 2) fn_00bc8580(d, (void*)s->m_12, n); s->m_12 += n; return 1; } }
// as ._Z10f_00a41278P11St_00a41278Pvj 00a41278
