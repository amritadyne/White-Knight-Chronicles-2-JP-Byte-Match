#include "wkc2.h"
struct N { int z; N *a, *b; }; struct S { char p[12208]; N *t, *h; };
extern "C" int fn_00804bf0(S* s, N* n) { if (!n) return 0; N* t = s->t; if (t) { n->a = t; t->b = n; } else s->h = n; s->t = n; return 1; }
