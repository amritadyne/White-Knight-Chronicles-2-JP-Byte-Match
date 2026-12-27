#include "wkc2.h"
struct T { int a; u32 v; int c; u32 f; }; struct N { int z; N* n; int y[2]; T t; }; struct S { int z; N* h; };
extern "C" N* fn_00081e84(S* s) { N* r = 0; long m = 0; for (N* n = s->h; n; n = n->n) { T* t = &n->t; if (!(t->f & 2)) { u32 v = t->v; if (v > m) { m = v; r = n; } } } return r; }
