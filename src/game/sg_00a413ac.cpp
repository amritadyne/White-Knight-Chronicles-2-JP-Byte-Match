#include "wkc2.h"
struct St_00a413ac { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };
#define ER(x) { s->m_24 = x; return 0; }
extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }
u32 f_00a413ac(St_00a413ac* s, u32 n) { if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= (u32)s->m_12) ER(2) if (!s->m_12) ER(2) if (s->m_8 - (u32)s->m_12 >= n) { if (s->m_16 == 1) fn_00bc80a0((void*)s->m_12, 0, n); s->m_12 = s->m_12 + n; return 1; } ER(8) }
// as ._Z10f_00a413acP11St_00a413acj 00a413ac
