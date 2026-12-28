#include "wkc2.h"
struct M { char p[256]; void* t; }; struct S1 { char p[8]; M* m; }; struct SS { char p[108]; S1* s; }; extern "C" { extern SS* g_00671e80_0; bool fn_0041da5c(void*); bool fn_0041da7c(void*); bool fn_0041dca4(void*); bool fn_0041dbe0(void*); }
extern "C" {
extern "C" bool fn_00671e80(void* s, u16 k) { S1* a = g_00671e80_0->s; if (a) { M* m = a->m; if (m) { void* t = m->t; if (t) switch (k) { case 0: return fn_0041da5c(t); case 1: return fn_0041da7c(t); case 2: return fn_0041dca4(t); case 3: return fn_0041dbe0(t); } } } return false; }
}
