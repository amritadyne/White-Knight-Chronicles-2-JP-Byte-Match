#include "wkc2.h"
extern "C" { void fn_0004dfc8(void*, u32, int, int, int); struct S { char p[274]; short k; }; struct W { char p[404]; u32 v; };
extern "C" void fn_00777c54(S* s, W* w) { u32 v = w->v; fn_0004dfc8(w, v, 1816, 1, 0); fn_0004dfc8(w, v, 1736, 1, 0); fn_0004dfc8(w, v, 1830, 1, 0); if (s->k == 0) fn_0004dfc8(w, v, 1816, 1, 1); else if (s->k == 1) fn_0004dfc8(w, v, 1830, 1, 1); } }
