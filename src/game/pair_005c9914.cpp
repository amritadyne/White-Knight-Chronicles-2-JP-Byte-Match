#include "wkc2.h"
#include "wkc2.h"
struct Y { char z[264]; void *a264, *a268, *a272; char z1[8]; void* a284; char z2[8]; void* a296; }; struct Q8 { char z[8]; Y* y; }; struct G { char z[76]; void* a76; char z1[28]; Q8* q; char z2[16]; void* a128; char z3[12]; void* a144; }; extern G* g_014a54b8;
extern "C" { G* fn_00412db0(void*, int); void fn_00412b40(void*, int, int, float, int); void fn_00412af8(void*, int, u32); }
extern "C" int fn_005c9914(void*, int h, int m, int s) { void* c = g_014a54b8->q->y->a296; if (c && fn_00412db0(c, 3)) { fn_00412b40(c, 3, 0, 0.0f, 1); fn_00412af8(c, 3, m * 60 + h * 3600 + s); } return 1; }
