#include "wkc2.h"
struct E { int a, b, k, c[4]; }; struct T { E e[8]; u32 find(int x, u32 n) { for (u32 i = 0; i < n; i++) if (e[i].k == x) return i; return 0; } }; struct S { char p[62]; u8 n; char q[65]; T t; };
extern "C" u32 fn_0039cdf8(S* s, int x) { const E* e = s->t.e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return i; return 0; }
