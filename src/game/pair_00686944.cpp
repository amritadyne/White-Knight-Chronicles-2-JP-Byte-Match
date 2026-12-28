#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
typedef bool FLT;
#define WW W
 typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[196]; u32 a196; u32 a200; u32 a204; u32 a208; u32 a212; FLT a216; char z217[23]; u32 a240; void* a244; char z248[128]; u32 a376; char z380[68]; u16 a448; };
struct unk_00686944_l { u64 f_0; u32 f_8; u32 f_c; u32 f_10; u32 f_14; }; 
extern "C" {
void fn_00053060(WW*, void*, u32); int fn_0002b8ec(K, void*, u32); void fn_0004e738(WW*, void*, int, int); void fn_0004dbfc(WW*, void*, int, int, u16);

extern "C" int fn_00686944(S* s, W* w) { LT v1; LT v25; LT v50; if (s->a216 != 0) { if (w != 0) { void* v = w->v; WW* d = (WW*)w; s->a216 = 0; fn_00053060(d, v, s->a196); for (v1 = 0; v1 < 10; v1++) { fn_00053060(d, v, s->a200 + v1); } for (v25 = 0; v25 < 3; v25++) { fn_00053060(d, v, s->a204 + v25); fn_00053060(d, v, s->a208 + v25); } for (v50 = 0; v50 < 7; v50++) { fn_00053060(d, v, s->a212 + v50); } fn_0002b8ec(K(16), (void*)s->a376, 512); if (s->a244 != 0) { fn_0002b8ec(K(16), s->a244, s->a240 * 4); } s->a244 = 0; fn_0004e738(d, v, 1023, 0); fn_0004dbfc(d, v, 1023, 3, u16(s->a448)); return 1; } } return 0; }
}
