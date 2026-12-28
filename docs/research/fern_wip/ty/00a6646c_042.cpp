// flags: -O2
#include "wkc2.h"
struct St { u32 m_0; int m_4; u32 m_8; char* m_12; int m_16; int m_20; int m_24; };
struct Er { int a, b; }; struct Ls { int m_0; Er* m_4; }; struct Dd { Ls* a; u32 b; }; extern "C" u32 fn_00a4163c(St*, int*);
void f(St* s, Dd* d) { Ls* p = d->a; u32 h__ = (u32)p; u32 n = d->b; fn_00a4163c(s, &p->m_0); u32 t = 4; if (p->m_0 > 0) { int i; if (s->m_16 == 2) { t = (u32)(p + 1); p->m_4 = (Er*)t; } for (i = 0; i < p->m_0; i++) { fn_00a4163c(s, &((Ls*)h__)->m_4[i].b); fn_00a4163c(s, &p->m_4[i].a); } t += i * 8; } else if (s->m_16 == 2) p->m_4 = 0; if ((u32)p + n < t) s->m_24 = 1; }
// as ._Z1fP2StP2Dd 00a6646c
