#include "wkc2.h"
struct E { u16 z; u16 k; char p[8]; }; struct S { char p[31280]; E e[9]; char q[6]; u8 n; E* find(int x) { for (int i = 0; i < n; i++) if (e[i].k == x) return &e[i]; return 0; } };
extern "C" E* fn_00238710(S* s, u16 x) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
