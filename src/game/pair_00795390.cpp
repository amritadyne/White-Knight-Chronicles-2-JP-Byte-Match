#include "wkc2.h"
extern "C" { int fn_0005a600(void*, void*, int, int); int fn_0005a71c(void*, void*, int, int, int); struct S { char p[264832]; int a, b, c, d, e; char q[17]; bool on; }; struct W { char p[404]; u32 v; };
extern "C" void fn_00795390(S* s, W* w0) { W* w = (W*)w0; void* v = (void*)w->v; if (!s->on) { s->a = fn_0005a600(w, v, 100, 840); s->b = fn_0005a71c(w, v, 1255, 6, 840); s->c = fn_0005a71c(w, v, 1258, 6, 840); s->d = fn_0005a71c(w, v, 1261, 6, 840); s->e = fn_0005a71c(w, v, 1328, 3, 840); s->on = true; } } }
