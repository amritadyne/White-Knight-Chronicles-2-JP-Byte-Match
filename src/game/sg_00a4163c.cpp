#include "wkc2.h"
struct St_00a4163c { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };
#define ER(x) { s->m_24 = x; return 0; }
extern "C" { int fn_00a40210(void*, int); int fn_00a40248(const void*, void*); }
u32 f_00a4163c(St_00a4163c* s, int* v) { if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (s->m_8 <= (u32)s->m_12) ER(2) if (!s->m_12) ER(2) if (s->m_8 - (u32)s->m_12 >= 4) { int r = -1; if (s->m_16 == 1) r = fn_00a40210((void*)s->m_12, *v); else if (s->m_16 == 2) r = fn_00a40248((void*)s->m_12, v); if (r) ER(0) s->m_12 += 4; return 1; } ER(8) }
// as ._Z10f_00a4163cP11St_00a4163cPi 00a4163c
