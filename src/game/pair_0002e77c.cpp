#include "wkc2.h"
struct N { N *a, *b; N* ins(N* n) { N* t = b; b = n; if (t) t->a = n; n->b = t; n->a = this; return this; } };
static inline void ins(N* s, N* n) { N* t = s->b; s->b = n; if (t) t->a = n; n->b = t; n->a = s; }
extern "C" N* fn_0002e77c(N* s, N* n) { N* r = s; N* t = s->b; if (t) { s->b = n; t->a = n; } else s->b = n; n->b = t; n->a = r; return r; }
