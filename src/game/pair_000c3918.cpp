#include "wkc2.h"
extern "C" int fn_00bc3740(void*);
struct H { void* p; void rel() { if (p) { fn_00bc3740(p); p = 0; } } }; struct S { int z; H h; };
extern "C" void fn_000c3918(S* s) { s->h.rel(); }
