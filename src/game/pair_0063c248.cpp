#include "wkc2.h"
#define WW W
 typedef int LT; typedef bool BT; struct BITS { BT b31 : 1; BT b30 : 1; BT b29 : 1; BT b28 : 1; BT b27 : 1; BT b26 : 1; BT b25 : 1; BT b24 : 1; BT b23 : 1; BT b22 : 1; BT b21 : 1; BT b20 : 1; BT b19 : 1; BT b18 : 1; BT b17 : 1; BT b16 : 1; BT b15 : 1; BT b14 : 1; BT b13 : 1; BT b12 : 1; BT b11 : 1; BT b10 : 1; BT b9 : 1; BT b8 : 1; BT b7 : 1; BT b6 : 1; BT b5 : 1; BT b4 : 1; BT b3 : 1; BT b2 : 1; BT b1 : 1; BT b0 : 1; }; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[324]; u32 a324; u32 a328; u32 a332; u32 a336; u32 a340; char z344[108]; u16 a452; char z454[6]; union { u32 a460; BITS b460; }; char z464[26]; u16 a490; };
 
extern "C" {
int fn_00053060(WW*, void*, u32);

extern "C" int fn_0063c248(S* s, W* w) { LT v1; LT v36; LT v84; if (s->b460.b30 != 0) { if (w != 0) { void* v = w->v; WW* d = (WW*)w; fn_00053060(d, v, s->a324); for (v1 = 0; v1 < 10; v1++) { fn_00053060(d, v, s->a328 + v1); } for (v36 = 0; v36 < s->a452; v36++) { fn_00053060(d, v, v36 + s->a332); } for (v84 = 0; v84 < s->a490; v84++) { fn_00053060(d, v, v84 + s->a336); } fn_00053060(d, v, s->a340); s->b460.b30 = 0; return 1; } } return 0; }
}
