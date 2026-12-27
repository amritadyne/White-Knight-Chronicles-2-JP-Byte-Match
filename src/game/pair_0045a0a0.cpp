#include "wkc2.h"
struct E { int k; char p[180]; }; struct S { char p[16]; E* e; char q[20]; u32 n; E* find(int x) { E* e = this->e; for (u32 i = 0; i < n; i++, e++) if (e->k == x) return e; return 0; } };
static inline E* find(S* s, int x) { for (u32 i = 0; i < s->n; i++) if (s->e[i].k == x) return &s->e[i]; return 0; }
extern "C" E* fn_0045a0a0(S* s, int x) { E* r = 0; for (u32 i = 0; i < s->n; i++) if (s->e[i].k == x) { r = &s->e[i]; break; } return r; }
