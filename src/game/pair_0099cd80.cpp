#include "wkc2.h"
struct N { int z; N* n; }; struct S { int z; N* h; int c; };
extern "C" int fn_0099cd80(S* s, N* n) { if (!n) return 0; if (!s->h) s->h = n; else { N* p = s->h; while (p->n) p = p->n; p->n = n; } s->c++; return 1; }
