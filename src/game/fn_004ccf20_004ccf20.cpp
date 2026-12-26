#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc4790(void*, void*);
extern "C" u32 fn_00bc6850(void*, int);
extern "C" void __attribute__((noinline)) stub_004cc824(void*, float) { __asm__(""); }
#include "wkc2_ref.h"
extern "C" void* g_01550c20; extern "C" void* g_01550c04; struct G { char p[12]; u32 f12; }; extern "C" G* g_014a54b8;
struct E { char c[212]; }; struct A { char p[48]; E a[15]; char q[16]; u16 n; char r[18]; bool f3264, f3265; int f3268; char s[24]; Res f3296; };
extern "C" void fn_004ccf20(A* t) { if (t->f3265 && t->f3264) { float k; switch (g_014a54b8->f12) { case 1: k = 72; break; case 0: k = 36; break; case 2: case 3: k = 144; break; default: k = 0; break; } u32 n = fn_00bc6850(g_01550c04, 0); if (t->f3268 > 0) { t->f3268--; k = 0; } else k = (float)n / k; void* g = g_01550c20; { Res r(t->f3296); fn_00bc4790(g, r.p); } for (int i = 0; i < t->n; i++) stub_004cc824(&t->a[i], k); } }
