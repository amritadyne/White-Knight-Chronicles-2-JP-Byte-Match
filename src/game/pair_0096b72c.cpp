#include "wkc2.h"
struct N { int z[2]; N* a; N* b; }; struct S { int z[2]; N* h; int c; };
extern "C" N* fn_0096b72c(S* s, N* n) { N* r = 0; if (n) { r = n; N* a = n->a; N* b = n->b; if (a) a->b = b; if (b) b->a = a; if (!a) s->h = b; s->c--; } return r; }
