#include "wkc2.h"
#include "wkc2.h"
struct M { char p[404]; u32 v; }; struct S { char p[204]; u32 a, b, c; u32 on : 1, x : 31; char q[48]; u16 n; }; extern "C" void fn_00bc89e0(M*, u32, u32);
extern "C" void fn_00837110(S* s, M* m) { u32 v = m->v; if (!s->on) return; for (int i = 0; i < s->n; i++) fn_00bc89e0(m, v, i + s->c); for (s64 i = 0; i < 2; i++) fn_00bc89e0(m, v, s->b + i); fn_00bc89e0(m, v, s->a); s->on = 0; }
