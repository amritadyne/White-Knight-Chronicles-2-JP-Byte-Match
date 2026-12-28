#include "wkc2.h"
#define WW W
 typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[132]; u32 a132; u32 a136; u32 a140; char z144[8]; u8 a152; char z153[151]; u8 a304; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool);

extern "C" int fn_007c10a8(S* s, int a1, W* w) { LT v1; void* v = w->v; WW* d = (WW*)w; fn_0004dfc8(d, v, 238, 1, 0); s->a152 = (u8)(0); s->a304 = (u8)(0); for (v1 = (int)(0); v1 < 5; v1++) { fn_0004dfc8(d, v, (u32)((char*)s->a132 + v1), 1, 0); } fn_0004dfc8(d, v, (u32)(s->a136), 1, 0); fn_0004dfc8(d, v, (u32)(s->a140), 1, 0); return 1;}
}
