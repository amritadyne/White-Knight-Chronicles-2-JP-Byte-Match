#include "wkc2.h"
struct E { int k, v; }; struct T { E e[8]; u32 find(int x, u32 n) { for (u32 i = 0; i < n; i++) if (e[i].k == x) return i; return 0; } }; struct S { char p[61]; u8 n; T t; };
extern "C" u32 fn_0039cd5c(S* s, int x) { const E* e = s->t.e; for (u32 i = 0; i < s->n; i++, e++) if (e->k == x) return i; return 0; }
