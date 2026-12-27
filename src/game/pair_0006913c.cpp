#include "wkc2.h"
struct K { u64 a, b; }; struct N; struct D { u64 a, b; char p[16]; N* n; bool eq(const K* k) { return a == k->a && b == k->b; } }; struct N { D* k; }; struct S { char p[168]; N* h; };
extern "C" N* fn_0006913c(S* s, const K* p) { N* n = s->h; if (n) { do { if (n->k->a == p->a && n->k->b == p->b) return n; n = n->k->n; } while (n); } return 0; }
