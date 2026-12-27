#include "wkc2.h"
#include "wkc2.h"
struct E { E() {} u8 on; u32 a, b; E* pv; E* nx; }; struct S { S() {} char p0[16276]; E e[20]; E* hd; };
extern "C" int fn_00333900(S* s, u32 a, int b) { E* e = 0; for (u32 i = 0; i != 20; i++) if (!s->e[i].on) { e = &s->e[i]; break; } if (!e) return 0; E* t = s->hd; if (t) { while (t->nx) t = t->nx; t->nx = e; } e->nx = 0; e->on = 1; e->pv = t; e->b = b; e->a = a; if (!s->hd) s->hd = e; for (E* p = s->hd; p->nx; p = p->nx) ; return 0;}
