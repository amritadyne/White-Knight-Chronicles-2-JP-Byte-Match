#include "wkc2.h"
struct X { int z; u32 v; int y; u32 f; }; struct E { int z; E* n; int y[2]; X x; }; struct S { int z; E* h; }; extern "C" u32 fn_00bda8b4(void*, int);
extern "C" E* fn_00082040(S* s, void* t) { u32 k = fn_00bda8b4(t, 15); E* e = s->h; while (e) { X* x = &e->x; if (!(x->f & 2) && x->v >= k) break; e = e->n; } return e; }
