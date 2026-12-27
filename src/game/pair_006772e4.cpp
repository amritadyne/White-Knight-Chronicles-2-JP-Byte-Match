#include "wkc2.h"
struct S { char p[116]; u32 a; u32 c; char q[80]; u32 on : 1, x : 31; }; struct W { char p[404]; void* v; }; extern "C" { void fn_00053060(void*, void*, u32); u32 fn_00048e64(void*, int, int);
extern "C" void fn_006772e4(S* s, W* w) { if (!w) return; void* v = w->v; if (!s->on) return; fn_00053060(w, v, s->a); for (int i = 0; i < 5; i++) fn_00053060(w, v, fn_00048e64(w, 254, 610) + i); fn_00053060(w, v, s->c); s->on = 0; } }
