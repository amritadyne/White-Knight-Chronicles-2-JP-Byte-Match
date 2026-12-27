#include "wkc2.h"
struct E { char p[4]; u16 h; char q[22]; }; struct S { char p[62]; u8 n; char q[65]; E e[4]; E* g(u32 i) { return e + i; } };
extern "C" int fn_003a0534(S* s, u32 i, u16 m) { if (i < s->n) { E* e = s->g(i); e->h &= ~m; return e->h; } return 0; }
