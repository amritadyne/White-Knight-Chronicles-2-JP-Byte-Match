#include "wkc2.h"
struct K { u32 a, b, c; };
typedef bool FLT;
#define WW W
 typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[196]; u32 a196; u32 a200; u32 a204; FLT a208; char z209[27]; u16 a236; char z238[6]; u16 a244; char z246[6]; u32 a252; u32 a256; };
struct unk_006638c4_l { u64 f_0; u32 f_8; u32 f_c; u32 f_10; u32 f_14; }; 
extern "C" {
int fn_00053060(WW*, void*, u32); K fn_0002b48c(int); void fn_0002b8ec(K, u32, int); void fn_0004e738(WW*, void*, int, int); void fn_0004dbfc(WW*, void*, int, int, u16);

extern "C" int fn_006638c4(S* s, W* w) { LT v1; LT v25; if (s->a208 != 0) { if (w != 0) { void* v = w->v; WW* d = (WW*)w; s->a208 = 0; fn_00053060(d, v, s->a196); for (v1 = 0; v1 < 10; v1++) { fn_00053060(d, v, s->a200 + v1); } for (v25 = 0; v25 < 16; v25++) { fn_00053060(d, v, s->a204 + v25); } fn_0002b8ec(fn_0002b48c(16), s->a252, 512); fn_0002b8ec(fn_0002b48c(16), s->a256, 4096); fn_0004e738(d, v, 1023, 0); fn_0004dbfc(d, v, 1023, 3, u16(s->a236)); fn_0004e738(d, v, 1203, 0); fn_0004dbfc(d, v, 1203, 3, u16(s->a244)); return 1; } } return 0; }
}
