#include "wkc2.h"
#include "wkc2.h"
struct Y { char z[264]; void *a264, *a268, *a272; char z1[8]; void* a284; char z2[8]; void* a296; }; struct Q8 { char z[8]; Y* y; }; struct G { char z[76]; void* a76; char z1[28]; Q8* q; char z2[16]; void* a128; char z3[12]; void* a144; }; extern G* g_014a54b8;
struct S { char z[4456]; u64 a : 32, f : 1, g : 1, r : 30; }; extern "C" { int fn_003df148(void*, int); u8 fn_003df2cc(void*); }
extern "C" int fn_0080d5f0(S* s) { if (!g_014a54b8->q) return 0; if (!g_014a54b8->q->y) return 0; void* c = g_014a54b8->q->y->a264; if (!c) return 0; s->f = fn_003df148(c, 9); if ((int)s->g || fn_003df2cc(c)) s->f = 1; return 1; }
