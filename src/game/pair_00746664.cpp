#include "wkc2.h"
extern "C" { void fn_0004dfc8(void*, u32, int, int, int); struct S { char p[122]; short k; }; struct W { char p[404]; u32 v; };
extern "C" void fn_00746664(S* s, W* w) { u32 v = w->v; fn_0004dfc8(w, v, 917, 1, 0); fn_0004dfc8(w, v, 1736, 1, 0); fn_0004dfc8(w, v, 918, 1, 0); if (s->k == 0) fn_0004dfc8(w, v, 917, 1, 1); else if (s->k == 1) fn_0004dfc8(w, v, 1736, 1, 1); else if (s->k == 2) fn_0004dfc8(w, v, 918, 1, 1); } }
