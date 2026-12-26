#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc4790(void*, void*);
extern "C" u32 fn_00bc6850(void*, int);
extern "C" void __attribute__((noinline)) stub_004d404c(void*, float) { __asm__(""); }
#include "wkc2_ref.h"
extern "C" void* g_01550c20; extern "C" void* g_01550c04; struct G { char p[12]; u32 f12; }; extern "C" G* g_014a54b8;
struct A { char p[44]; bool b44, b45; char q[2]; u32 f48; char r[16]; Res f68; void* f72; Res f76; };
extern "C" void fn_004d4c3c(A* t) { if (t->b45) { u32 k; switch (g_014a54b8->f12) { case 1: k = 2; break; case 0: k = 1; break; case 2: case 3: k = 4; break; default: k = 0; break; } u32 n = fn_00bc6850(g_01550c04, 1); int m = t->f48; void* g = g_01550c20; { Res r(t->f76); fn_00bc4790(g, r.p); } if (t->b44) { stub_004d404c(t->f72, (float)n / (float)(k * m)); { Res r(t->f68); fn_00bc4790(g, r.p); } } } }
