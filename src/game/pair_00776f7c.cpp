#include "wkc2.h"
typedef bool FLT;
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[860]; u32 a860; char z864[143448]; u16 a144312; char z144314[2]; u16 a144316; char z144318[10]; u16 a144328; char z144330[27]; FLT a144357; char z144358[103762]; u16 a248120; char z248122[6]; u16 a248128; u16 a248130; char z248132[52772]; u16 a300904; };
 
extern "C" {
void fn_0004dbfc(WW*, void*, int, int, u16); void fn_0004dfc8(WW*, void*, u32, int, bool);

extern "C" int fn_00776f7c(S* s, int a1, W* w) { u16 v1; LT v2;  void* v = w->v; WW* d = (WW*)w; s->a144357 = 0; fn_0004dbfc(d, v, 1811, 3, u16((u16(s->a144312)))); fn_0004dbfc(d, v, 2076, 3, u16(s->a248120)); fn_0004dbfc(d, v, 2106, 3, u16(s->a248128)); fn_0004dbfc(d, v, 1840, 3, u16(s->a144316)); fn_0004dbfc(d, v, 1952, 3, u16(s->a144328)); fn_0004dbfc(d, v, 2131, 3, u16(s->a300904)); for (v2 = 0; v2 < 2; v2++) { fn_0004dfc8(d, v, s->a860 + v2, 1, 0); } fn_0004dfc8(d, v, 1749, 1, 0); fn_0004dbfc(d, v, 2109, 1, u16(s->a248130)); return 1;  }
}
