#include "wkc2.h"
extern "C" { int fn_00053060(void*, void*, u32); } struct S { char p[9420]; u32 a, b; char q[74]; bool on; }; struct W { char p[404]; u32 v; };
static inline void rel(W* w, void* v, u32& b, int n) { for (int i = 0; i < n; i++) fn_00053060(w, v, b + i); }
extern "C" void fn_00804dcc(S* s, W* w) { if (w == 0) return; void* v = (void*)w->v; if (!s->on) return; rel(w, v, s->b, 8); fn_00053060(w, v, s->a); s->on = false; return; }
