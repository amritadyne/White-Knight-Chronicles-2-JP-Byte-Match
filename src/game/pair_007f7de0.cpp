#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_007f7de0_a3; struct S { char z0[36]; u32 a36; char z40[76]; u32 a116; u32 a120; u32 a124; }; struct S3 { char z0[4]; u32 a4; };
struct unk_007f7de0_a3 { char pad_0[4]; u32 f_4; }; 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); void fn_00053060(WW*, void*, u32); int fn_007e8b38(u32, u32, int); int fn_0004365c(W*, S*);

extern "C" int fn_007f7de0(S* s, int a1, W* w, S3* a3) { LT v1;  if (w != 0) { void* he5_ = w->v; if (s->a36 != 0) { if (a3 != 0) { void* v = he5_; WW* d = (WW*)w; fn_0004dfc8(d, (void*)((v)), 29, 1, 0); fn_0004dfc8(d, (void*)((v)), 36, 1, 0); fn_00053060(d, v, s->a116); fn_00053060(d, v, s->a120); fn_00053060(d, v, s->a124); for (v1 = 0; v1 < 7; v1++) { fn_00053060(d, v, FIELD(u32, (char*)s + v1 * 4, 180)); fn_00053060(d, v, FIELD(u32, (char*)s + v1 * 4, 212)); } fn_007e8b38(s->a36, a3->a4, 2); fn_0004365c(w, s); } } } return 1;  }
}
