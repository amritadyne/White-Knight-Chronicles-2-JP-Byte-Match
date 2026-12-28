#include "wkc2.h"
#include "wkc2.h"
struct V5 { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); virtual void f(void*, u8); }; struct S { int z[2]; V5* o; char* a; char* b; char* c; u8 k; }; extern "C" { void fn_00bc4910(void*, int, int, void*, void*); void fn_00bc4640(void*, int, void*); void fn_00bc4650(void*); void fn_00bc4920(void*); }
extern "C" void fn_000cb67c(S* s, void* g) { s->o->f(g, s->k); fn_00bc4910(g, 2, 2, s->b - 4, s->c - 4); char** q = &s->a; fn_00bc4640(g, 1, *q + 16); fn_00bc4640(g, 2, *q + 80); fn_00bc4650(g); fn_00bc4920(g); }
