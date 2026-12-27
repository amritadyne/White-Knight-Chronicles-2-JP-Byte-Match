#include "wkc2.h"
#include "wkc2.h"
struct Y { char z[264]; void *a264, *a268, *a272; char z1[8]; void* a284; char z2[8]; void* a296; }; struct Q8 { char z[8]; Y* y; }; struct G { G() {} char z[76]; void* a76; char z1[28]; Q8* q; char z2[16]; void* a128; char z3[12]; void* a144; }; extern G* g_014a54b8;
struct S { char z[4400]; u64 a : 37, f : 1, f2 : 1, r : 25; }; struct D { char z[28]; void* p; }; extern D* g_014fae3c; extern float g_011af92c; extern "C" { void fn_00bc93f0(void*, int, int); int fn_00bc9400(void*, int, int, int, int); void fn_00bc9e30(void*, float, float, int); }
extern "C" void fn_008adbfc(S* s) { void* c = g_014a54b8->a76; if (c) { fn_00bc93f0(c, 2, 1); fn_00bc9400(c, 2, 32, 1, 1); s->f = 0; s->f2 = 0; void* q = g_014fae3c->p; if (q) fn_00bc9e30(q, 0.0f, g_011af92c, 2); } }
