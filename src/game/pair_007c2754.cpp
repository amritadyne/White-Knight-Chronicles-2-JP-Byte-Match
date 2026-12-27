#include "wkc2.h"
struct Q { char z[108]; int a; }; struct S { char z[36]; void* h; char y[2864]; Q* q; }; extern "C" { u32 fn_006bd214(void*); u16 fn_006abc88(void*, s16);
extern "C" int fn_007c2754(S* s) { if (!s->q->a) return 0; u32 a = fn_006bd214(s->h); u32 b = fn_006abc88(s->h, s->q->a - 1); if (b == 90) { if (a > 90) return 1; if (a <= 70) return 1; return 0; } if (a > b || a < b - 9) return 1; return 0; } }
