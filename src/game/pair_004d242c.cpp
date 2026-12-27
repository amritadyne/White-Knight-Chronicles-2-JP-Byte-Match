#include "wkc2.h"
extern "C" void fn_00bc3740(void*); extern "C" void fn_00bc37a0(void*); struct H { u32 p; void rel() { if (p) { fn_00bc3740((void*)p); p = 0; } } void operator=(const H& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0((void*)p); } } }; struct S { char p[3092]; H h; };
extern "C" void fn_004d242c(S* s, const H* o) { s->h = *o; }
