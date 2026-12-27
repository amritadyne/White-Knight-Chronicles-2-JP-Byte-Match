#include "wkc2.h"
struct N { int z; N *a, *b; }; struct S { char p[12208]; N *h, *t; };
extern "C" int fn_00804bac(S* s, N* n) { if (!n) return 0; if (s->h) { n->b = s->t; s->t->a = n; } else s->h = n; s->t = n; return 1; }
