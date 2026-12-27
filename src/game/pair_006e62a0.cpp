#include "wkc2.h"
extern "C" { int fn_0005a600(void*, void*, int, int); int fn_0005a71c(void*, void*, int, int, int); struct S { char p[748]; int a, b, c, d, f, e; char q[25]; bool on; }; struct W { char p[404]; u32 v; };
extern "C" void fn_006e62a0(S* s, W* w0) { W* w = (W*)w0; void* v = (void*)w->v; if (!s->on) { s->a = fn_0005a600(w, v, 100, 100); s->b = fn_0005a71c(w, v, 233, 7, 100); s->c = fn_0005a71c(w, v, 271, 7, 100); s->d = fn_0005a71c(w, v, 250, 7, 100); s->f = fn_0005a71c(w, v, 39, 2, 100); s->e = fn_0005a71c(w, v, 1328, 3, 100); s->on = true; } } }
