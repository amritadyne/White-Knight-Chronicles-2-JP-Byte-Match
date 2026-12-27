#include "wkc2.h"
#include "wkc2.h"
struct Q3 { int a, b, c; }; struct S { int a0, a4, a8, a12, a16; char z0[54720]; char o[4]; u32 k; char z1[12]; int q0; int qn; char z2[36732]; u32 h64, h68, h72; char z3[2400]; u32 p0, p1, p2; int f0, f4; int p5; bool on; char z4[3]; u32 x, y, w; int last; };
extern "C" { int fn_00bce7a8(void*, char*, u32, u32); void fn_00bc2f10(char*, char*, int); }
extern "C" void fn_00012320(S* s) { int n; if (!s->on) return; char b[30721]; u32 lo, hi; lo = s->p0; __typeof__(s->x) x_0 = s->x; hi = x_0; if (hi <= lo) { hi = s->p0; lo = s->x; } n = fn_00bce7a8(s->o, b, lo, hi - lo); b[n] = 0; char* d = (char*)s->a4; fn_00bc2f10(d, b, 30721); d[30720] = 0;}
