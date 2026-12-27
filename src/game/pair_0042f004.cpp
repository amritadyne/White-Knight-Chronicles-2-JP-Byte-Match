#include "wkc2.h"
struct E { int k; int z; }; struct S { char p[52]; E* e; int q; u32 n; };
extern "C" u32 fn_0042f004(S* s, int k) { for (u32 i = 0; i < s->n; i++) { E* e = &s->e[i]; if (e->k == k) return i; } return 0; }
