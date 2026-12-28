#include "wkc2.h"
struct N { char p[216]; float k; N* a; N* b; }; struct S { char p[76]; N* h; };
extern "C" {
extern "C" int fn_00962e28(S* s, N* n) { if (!n) return 0; n->b = n->a = 0; N* e = s->h; if (!e) { s->h = n; return 1; } for (;; e = e->b) { if (e->k < n->k) { N* p = e->a; if (p) p->b = n; else s->h = n; n->a = p; n->b = e; e->a = n; return 1; } if (!e->b) { e->b = n; n->a = e; return 1; } } }
}
