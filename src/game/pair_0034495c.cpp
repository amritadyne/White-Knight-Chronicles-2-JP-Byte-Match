#include "wkc2.h"
struct S { u32 z[2]; u32 b; }; struct T { char p[271676]; bool on; char q[3]; float f; }; struct R { char p[160]; T* t; }; extern "C" { extern R* g_0034495c_0; int fn_0003f9e4(S*); float fn_0003fa18(void*); }
extern "C" {
extern "C" int fn_0034495c(S* s, int n) { int k = fn_0003f9e4(s); float f = 0.0f; if (n > 1) f = fn_0003fa18(&s->b); switch (k) { case 0: { T* t = g_0034495c_0->t; if (t) { t->on = 1; t->f = 0.0f;} break; } case 1: { T* t = g_0034495c_0->t; if (t) { t->on = 0; t->f = f;} break; } } return 1; }
}
