#include "wkc2.h"
extern "C" { int fn_00053060(void*, void*, u32); struct A { char p[37124]; u32 k; char q[4]; u8 on; }; struct W { char p[404]; void* v; };
extern "C" void fn_00720964(A* a, W* w) { void* v = w->v; if (a->on) { fn_00053060(w, v, a->k); a->on = 0; } } }
