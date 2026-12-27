extern "C" void stub_any();
#include "wkc2_lock.h"
struct V_00bdbba8 { virtual void z0(); virtual void z1(); virtual void z2(); virtual void z3(); virtual void* f(int, void*); char q[2588]; Lock l; };
extern "C" void* fn_00bdbba8(V_00bdbba8* s, int a, void* b) { Guard<Lock> g(&s->l); return s->f(a, b); }
// as .fn_00bdbba8 00bdbba8
