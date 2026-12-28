#include "wkc2.h"
struct E { int k; char p[8700]; }; struct S { char p[164]; E* e; u32 z; int n; };
extern "C" {
extern "C" E* fn_0031fc14(S* s, int k) { E* e = s->e; for (int i = 0; i != s->n; i++, e++) if (e->k == k) return e; return s->e; }
}
