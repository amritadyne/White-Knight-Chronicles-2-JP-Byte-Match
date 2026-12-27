#include "wkc2.h"
#include "wkc2.h"
struct V8 { int a, b; }; extern "C" { int fn_00041b4c(const V8*); char* fn_00041bd0(const V8*); float fn_00041b94(const V8*); }
struct Q6 { char z[12]; u8 on; char z1[39]; int p; char z2[7]; union { u8 f; struct { u8 z7 : 5, f4 : 1, f2 : 1, f1 : 1; }; }; u16 z3; u16 k; }; struct GD { char z[64]; Q6* q; }; extern GD* g_014dc254;
extern "C" int fn_001ecaa4(const V8* a, int n) { if (n > 0) { Q6* q = g_014dc254->q; if (q->p && q->on) { if (fn_00041b4c(&a[0])) q->f &= ~2; else q->f |= 2; if (n != 1) { if (!fn_00041b4c(&a[1])) q->f |= 4; else q->f &= ~4; } return 0; } } return 1; }
