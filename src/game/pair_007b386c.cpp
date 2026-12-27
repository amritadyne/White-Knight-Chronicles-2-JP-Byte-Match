#include "wkc2.h"
struct S { char p[200]; int a[6]; char z[109945]; bool on; }; extern "C" { int fn_0005a600(void*, void*, int, int); int fn_0005a71c(void*, void*, int, int, int); } struct W { char p[404]; u32 v; }; 
extern "C" void fn_007b386c(S* s, W* w0) { W* w = (W*)w0; void* v = (void*)w->v; if (!s->on) { s->a[0] = fn_0005a600(w, v, 100, 860); s->a[1] = fn_0005a71c(w, v, 2389, 13, 860); s->a[2] = fn_0005a71c(w, v, 2437, 13, 860); s->a[3] = fn_0005a71c(w, v, 2405, 2, 860); s->a[4] = fn_0005a71c(w, v, 2402, 2, 860); s->a[5] = fn_0005a71c(w, v, 2408, 2, 860); s->on = true; } }
