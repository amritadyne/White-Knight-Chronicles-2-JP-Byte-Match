#include "wkc2.h"
extern "C" void fn_00bc3740(void*); extern "C" void fn_00bc37a0(void*); struct H { u32 p; void rel() { if (p) { fn_00bc3740((void*)p); p = 0; } } void operator=(const H& o) { if (this != &o) { rel(); u32 q = o.p; p = q; if (q) fn_00bc37a0((void*)q); }  } }; struct S { char p[176]; H h; char q[20]; int n; };
extern "C" void fn_000d5c74(S* s, const H* o) { s->n = 0; s->h = *o; }
