#include "wkc2.h"
extern "C" void fn_00bc3740(void*); struct H { void* p; void rel() { if (p) { fn_00bc3740(p); p = 0; } } }; struct S { int z; H a, b; };
extern "C" void fn_000d8d8c(S* s) { s->a.rel(); s->b.rel(); }
