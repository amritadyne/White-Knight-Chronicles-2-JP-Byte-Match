#include "wkc2.h"
struct St_00a67f50 { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };
struct Ls_00a67f50 { char m_0[21]; char m_21[19]; int m_40; char* m_44; }; struct Dd_00a67f50 { Ls_00a67f50* a; u32 b; }; extern "C" { u32 fn_00a4163c(St_00a67f50*, int*); u32 fn_00a41278(St_00a67f50*, void*, u32); }
void f_00a67f50(St_00a67f50* s, Dd_00a67f50* d) { Ls_00a67f50* p = d->a; u32 n = d->b; char* t = 0; fn_00a41278(s, p->m_0, 21); fn_00a41278(s, p->m_21, 17); fn_00a4163c(s, &p->m_40); if (s->m_16 == 2) { t = (char*)(p + 1); p->m_44 = t; } fn_00a41278(s, p->m_44, p->m_40); if (s->m_16 == 2) { t += p->m_40; *t = 0; } if ((char*)p + n < t) s->m_24 = 1; }
// as ._Z10f_00a67f50P11St_00a67f50P11Dd_00a67f50 00a67f50
