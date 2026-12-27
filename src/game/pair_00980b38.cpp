#include "wkc2.h"
struct V { int z; u32 v; }; struct D { V* v; int k; }; struct N { int z; N* n; D* d; }; struct S { char p[23056]; N* h; };
extern "C" u32 fn_00980b38(S* s, int x) { N* n = s->h; while (n) { N* c = n; n = n->n; if (c->d && c->d->k == x) return c->d->v->v; } return 0; }
