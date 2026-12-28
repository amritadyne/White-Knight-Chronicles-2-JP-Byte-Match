#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_006477d8_g3148; struct S { char z0[116]; u32 a116; char z120[45]; FLT a165; };
struct unk_006477d8_g3148 { float f_0; }; struct unk_006477d8_l { u16 f_0; u16 f_2; }; extern unk_006477d8_g3148 g_006477d8_0;
extern "C" {
int fn_0004ff0c(WW*, void*, u32); void fn_0004e14c(WW*, void*, int, int, void*, void*); void fn_0004517c(WW*, void*, u32, void*, void*, void*, float); void fn_0004fbe4(WW*, void*, u32, float, float, int);

extern "C" int fn_006477d8(S* s, int a1, W* w) { int t0; int t3; unk_006477d8_l l;  if (w != 0) { void* he1_ = w->v; if (s->a165 != 0) { void* v = he1_; WW* d = (WW*)w; t0 = fn_0004ff0c(d, v, (u32)(650)); if ((t0 & 0xff) == 0) { return 4; } } else { void* v = he1_; WW* d = (WW*)w; fn_0004e14c(d, v, 650, 0, &l, &l.f_2); l.f_0 = u16(l.f_0 + -42); l.f_2 = u16(l.f_2 + -21); fn_0004517c(d, v, s->a116, (char*)s + 144, &l, &l.f_2, 1.0f); t3 = fn_0004ff0c(d, v, (u32)(s->a116)); if ((t3 & 0xff) != 0) { return 3; } fn_0004fbe4(d, v, s->a116, 1.0f, float(g_006477d8_0.f_0 + g_006477d8_0.f_0), 1); return 3; } } return 3;  }
}
