#include "wkc2.h"
struct E { char p[404]; void* r; }; struct S { char p[124]; u32 z0, a, b, c, d, e; char q[44]; bool on; }; extern "C" void fn_00053060(E*, void*, u32);
extern "C" void fn_005e66d0(S* s, E* e) { if (!e) return; void* r = e->r; if (s->on) { for (u32 i = 0; i < 12; i++) fn_00053060(e, r, s->b + i); for (u32 i = 0; i < 12; i++) fn_00053060(e, r, s->c + i); for (u32 i = 0; i < 12; i++) fn_00053060(e, r, s->d + i); fn_00053060(e, r, s->e); fn_00053060(e, r, s->a); s->on = false; } }
