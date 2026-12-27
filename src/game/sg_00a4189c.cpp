#include "wkc2.h"
struct St_00a4189c { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };
#define ER(x) { s->m_24 = x; return 0; }
extern "C" { int fn_00a400d0(void*, int); int fn_00a400ec(const void*, void*); }
static inline int ck(St_00a4189c* s, u32 n) { if (s->m_0 != 0xABCDBCBA) return 5; if (s->m_24) return s->m_24; if (s->m_8 <= (u32)s->m_12) return 2; if (!s->m_12) return 2; return 0; }
u32 f_00a4189c(St_00a4189c* s, s8* v) { if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= (u32)s->m_12) ER(2) if (!s->m_12) ER(2) u32 left = s->m_8 - (u32)s->m_12; if (left < 1) ER(8) int r = -1; if (s->m_16 == 1) r = fn_00a400d0((void*)s->m_12, *v); else if (s->m_16 == 2) r = fn_00a400ec((void*)s->m_12, v); if (r) ER(0) s->m_12 += 1; return 1; }
// as ._Z10f_00a4189cP11St_00a4189cPa 00a4189c
