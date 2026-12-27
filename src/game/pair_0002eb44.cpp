#include "wkc2.h"
struct N { u32 f; int a; int z; N* n; }; struct S { int p[3]; N* h; }; struct T { char p[72]; int c; };
extern "C" int fn_0002eb44(T* t, S* s) { N* n = s->h; for (; n; n = n->n) if (n->f & 1) { n->a = 0; return 0; } t->c = 0; return 0; }
