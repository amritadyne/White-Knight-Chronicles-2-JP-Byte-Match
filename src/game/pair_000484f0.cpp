#include "wkc2.h"
struct P { char p[16]; u16 k; }; struct E { P* p; bool is(u16 k) { return k == p->k; } }; struct S { char p[8]; E* e; char q[20]; u32 n; };
extern "C" E* fn_000484f0(S* s, u16 k) { E* e = s->e; for (u32 i = 0; i < s->n; i++, e++) if (e->is(k)) return e; return 0; }
