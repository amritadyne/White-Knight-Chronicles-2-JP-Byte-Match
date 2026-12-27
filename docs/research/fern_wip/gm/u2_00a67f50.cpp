#include "wkc2.h"
struct St { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };
struct Ls { char m_0[21]; char m_21[19]; int m_40; char* m_44; }; struct Dd { Ls* a; u32 b; }; extern "C" { u32 fn_00a4163c(St*, int*); u32 fn_00a41278(St*, void*, u32); }
void f(St* s, Dd* d) { Ls* p = d->a; u32 n = d->b; char* t = 0; fn_00a41278(s, p->m_0, 21); fn_00a41278(s, p->m_21, 17); fn_00a4163c(s, &p->m_40); if (s->m_16 == 2) { t = (char*)(p + 1); p->m_44 = t; } fn_00a41278(s, p->m_44, p->m_40); if (s->m_16 == 2) { t += p->m_40; *t = 0; } if ((char*)p + n < t) s->m_24 = 1; }
// as ._Z1fP2StP2Dd 00a67f50
