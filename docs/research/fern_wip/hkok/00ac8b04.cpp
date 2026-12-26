extern "C" void stub_any();
#include "wkc2.h"
struct M { u64 z[5]; };
struct T { u32 z[4]; M m; T* nx; T* d; u32 z4; void* p; };
extern "C" bool fn_00c5eb48(T*);
extern "C" void fn_00adfe40(M*);
extern "C" void fn_00adfd88(M*);
void* f(T*); static void* g(T*) __attribute__((alias("_Z1fP1T")));
void* f(T* t) { fn_00c5eb48(t); fn_00adfe40(&t->m); void* r = t->p; if (r == 0) { T* d = t->d; if (d) { fn_00adfd88(&t->m); return g(d); } } fn_00adfd88(&t->m); return r; }
// as ._Z1fP1T 00ac8b04
