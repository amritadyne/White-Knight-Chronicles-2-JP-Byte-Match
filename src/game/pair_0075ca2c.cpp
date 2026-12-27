#include "wkc2.h"
extern "C" { int fn_0005a600(void*, void*, int, int); int fn_0005a71c(void*, void*, int, int, int); struct S { char p[70720]; int a, b, f, c, d, e; bool on; }; struct W { char p[404]; u32 v; };
extern "C" void fn_0075ca2c(S* s, W* w0) { W* w = (W*)w0; void* v = (void*)w->v; if (!s->on) { s->a = fn_0005a600(w, v, 100, 160); s->b = fn_0005a71c(w, v, 933, 8, 160); s->c = fn_0005a71c(w, v, 963, 2, 160); s->d = fn_0005a71c(w, v, 942, 2, 160); s->e = fn_0005a71c(w, v, 966, 2, 160); s->f = fn_0005a71c(w, v, 989, 13, 160); s->on = true; } } }
