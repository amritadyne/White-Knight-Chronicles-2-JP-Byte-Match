#include "wkc2.h"
struct K { s64 a, b; int nul() const { return !a && !b; } }; static inline int eq(const K* a, const K* b) { return a->a == b->a && a->b == b->b; } struct E { char p[128]; K k; char q[16]; }; struct H { u16 n; char p[14]; E e[1]; }; struct S { int z; H* h; };
extern "C" int fn_003c7e84(S* s, const K* k) { if (!k->nul()) { H* h = s->h; E* e = h->e; for (int i = 0; i < h->n; i++, e++) if (eq(&e->k, k)) return (s16)i; } return -1; }
