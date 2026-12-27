#include "wkc2.h"
extern "C" void fn_000e9958(void*, int); extern "C" void fn_000e98e4(void*); extern "C" void fn_000e9f08(void*); extern "C" void fn_00bc3740(void*); struct H { void* p; void rel() { if (p) { fn_00bc3740(p); p = 0; } } }; struct S { int z[2]; H h; };
extern "C" int fn_000ed754(S* s) { fn_000e9958(s, 0); s->h.rel(); fn_000e98e4(s); fn_000e9f08(s); return 0; }
