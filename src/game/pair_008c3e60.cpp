#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p0[116]; u32 p; char q[60]; u32 on : 1, x : 31; }; extern "C" void fn_00bc89e0(void*, void*, u32);
extern "C" void fn_008c3e60(S* s, E* e) { if (!e) return; void* r = e->r; if (!s->on) return; if (s->p) { for (int i = 11; i >= 0; i--) fn_00bc89e0(e, r, s->p + i); s->p = 0; } s->on = 0; }
