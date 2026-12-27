#include "wkc2.h"
#include "wkc2_vmath.h"
struct O { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); }; struct Q { char p[344]; O* o; }; struct G { char p[12]; Q* q; }; extern G* g_014fae3c;
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" void fn_004c1d30() { O* o = g_014fae3c->q->o; if (o) o->e(); }
