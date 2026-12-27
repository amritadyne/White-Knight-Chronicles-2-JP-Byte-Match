#include "wkc2.h"
struct E { int a[58]; }; struct Q { int z; E e[48]; u32 n; }; struct S { char p[142336]; Q q; };
extern "C" int fn_002aeef8(S* s, const E* v) { u32 n = s->q.n; if (n > 47) return -1; s->q.e[n] = *v; s->q.n = n + 1; return 0; }
