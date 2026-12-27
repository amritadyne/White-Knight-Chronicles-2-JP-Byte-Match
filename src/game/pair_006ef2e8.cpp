#include "wkc2.h"
struct W { char z[31341]; char t[8917]; u16 h; }; struct G { char z[184]; W* w; }; struct X { u16 h; u16 a, b, c; }; struct S { const char* n; };
extern "C" { extern G g_0150972c; u32 fn_00073a50(); void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*); void fn_00078b9c(char*); void fn_0008a354(X*); void fn_0008cd9c(u32, char*, char*, X*, int);
extern "C" void fn_006ef2e8(S* s) { if (s->n) { X x; char b[512]; char c[512]; u32 h = fn_00073a50(); fn_00bc2f30(c, 0, 512); fn_00bc2f30(b, 0, 512); fn_00bc31f0(c, s->n); fn_00078b9c(c); fn_0008a354(&x); x.h = g_0150972c.w->h - 24; fn_0008cd9c(h, c, b, &x, 0); char* t = g_0150972c.w->t; fn_00bc2f30(t, 0, 512); fn_00bc31f0(t, b); } else fn_00bc2f30(g_0150972c.w->t, 0, 512); } }
