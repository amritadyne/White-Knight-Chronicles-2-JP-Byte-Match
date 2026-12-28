#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_0090f998_a0_32c; struct unk_0090f998_a3; struct S { char z0[812]; unk_0090f998_a0_32c* a812; char z816[156]; u32 a972; u32 a976; u32 a980; u32 a984; char z988[776]; u32 a1764; u32 a1768; }; struct S3 { char z0[4]; u32 a4; };
struct unk_0090f998_a0_32c { char pad_0[10220]; u8 f_27ec; }; struct unk_0090f998_a3 { char pad_0[4]; u32 f_4; }; 
extern "C" {
void fn_00bc8110(WW*, void*, u32, int, bool); int fn_008f8d70(u32, int, u32, int);
static void __attribute__((noinline)) stub_0090f508(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_0090f998(S* s, int a1, W* w, S3* a3) { LT v1; unk_0090f998_a0_32c* v26; void* v = w->v; WW* d = (WW*)w; fn_00bc8110(d, v, 79, 1, 0); fn_00bc8110(d, v, 75, 1, 0); fn_00bc8110(d, v, (u32)(s->a972), 1, 0); fn_00bc8110(d, v, 76, 1, 0); fn_00bc8110(d, v, (u32)(s->a980), 1, 0); fn_00bc8110(d, v, 85, 1, 0); fn_00bc8110(d, v, (u32)(s->a976), 1, 0); fn_00bc8110(d, v, 79, 1, 0); fn_00bc8110(d, v, (u32)(s->a972), 1, 0); for (v1 = (int)(0); v1 < 2; v1++) { fn_00bc8110(d, v, (u32)(s->a984 + v1), 1, 0); fn_00bc8110(d, v, (u32)(s->a976 + v1), 1, 0); } fn_008f8d70((u32)(s->a812), (int)(s->a1764), (u32)(a3->a4), (int)(s->a1768)); if (s->a1764 == 0) { v26 = (unk_0090f998_a0_32c*)(s->a812); v26->f_27ec = u8(s->a1764); } stub_0090f508(s); return 1; }
}
