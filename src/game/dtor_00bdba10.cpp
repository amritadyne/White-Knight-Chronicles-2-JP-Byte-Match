#include "wkc2_lock.h"
struct V_00bdba10 { virtual void z0(); virtual void z1(); virtual void z2(); virtual void z3(); virtual void z4(); virtual void f(void*, int, void*); char q[2588]; Lock l; };
extern "C" void fn_00bdba10(V_00bdba10* s, void* c, int a, void* b) { Guard<Lock> g(&s->l); s->f(c, a, b); }
// as .fn_00bdba10 00bdba10
