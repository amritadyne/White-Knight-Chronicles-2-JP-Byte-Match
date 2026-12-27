#include "wkc2.h"
struct S { char p[124]; u32 a, c; char q[48]; u32 b; char r[46]; s16 n; u32 on : 1, x : 31; }; struct W { char p[404]; void* v; }; extern "C" void fn_00053060(void*, void*, u32);
extern "C" void fn_005e3098(S* s, W* w) { if (!w) return; void* v = w->v; if (!s->on) return; fn_00053060(w, v, s->a); fn_00053060(w, v, s->b); for (int i = 0; i < s->n; i++) fn_00053060(w, v, i + s->c); s->on = 0; }
