#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[124]; u32 a, b; u32 on : 1, x : 31; }; extern "C" void fn_00bc89e0(void*, void*, u32);
extern "C" void fn_0087643c(S* s, E* e) { void* r = e->r; if (!s->on) return; for (int i = 4; i >= 0; i--) fn_00bc89e0(e, r, s->b + i); fn_00bc89e0(e, r, s->a); s->on = 0; }
