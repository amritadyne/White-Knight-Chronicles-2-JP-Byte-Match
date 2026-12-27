#include "wkc2.h"
struct S { char p[188]; int k; }; struct E { u8 v, k; }; const E ta[3] = {{1, 1}, {2, 3}, {0, 0}};
extern "C" int fn_007d531c(S* s) { int k = s->k; for (const E* e = ta; e->k; e++) if (e->k == k) return e->v; return 0; }
