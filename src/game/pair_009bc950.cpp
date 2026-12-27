#include "wkc2.h"
struct E { u16 k; char p[18]; }; struct S { char p[40]; E e[648]; u16 n; };
extern "C" E* fn_009bc950(S* s, u16 x) { E* e = s->e; for (u16 i = 0; i < s->n; i++, e++) if (e->k == x) return e; return 0; }
