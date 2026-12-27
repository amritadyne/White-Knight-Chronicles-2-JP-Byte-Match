#include "wkc2.h"
extern "C" { int fn_00bc89e0(void*, void*, u32); struct S { char p[136]; u32 a; char* b; u32 c; u32 on : 1, x : 31; }; struct W { char p[404]; void* v; };
extern "C" void fn_0086f6a0(S* s, W* w) { if (!w) return; void* v = w->v; if (!s->on) return; fn_00bc89e0(w, v, s->a); for (int i = 0; i < 8; i++) fn_00bc89e0(w, v, (u32)(s->b + i)); fn_00bc89e0(w, v, s->c); s->on = 0; } }
