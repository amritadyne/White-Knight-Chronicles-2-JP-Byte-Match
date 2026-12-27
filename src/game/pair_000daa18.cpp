#include "wkc2.h"
extern "C" void fn_000c3918(void*); extern "C" void fn_000d8d8c(void*); extern "C" void fn_00bc3740(void*); struct H { void* p; void rel() { if (p) { fn_00bc3740(p); p = 0; } } }; struct S { char p[8]; int a[8]; H h; };
extern "C" void fn_000daa18(S* s) { fn_000c3918(s); fn_000d8d8c(&s->a); s->h.rel(); }
