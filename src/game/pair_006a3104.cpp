#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[194]; u16 a194; char z196[100]; u32 a296; char z300[4]; u32 a304; char z308[1040]; u16 a1348; u16 a1350; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, int); void fn_0004e738(WW*, void*, int, short); int fn_0004e7d0(WW*, void*, u32); int fn_0004daa4(WW*, void*, int, void*, void*);

extern "C" void fn_006a3104(S* s, W* w, int a2, u8 a3) { if (w != 0) { void* v = w->v; WW* d = (WW*)w; fn_0004dfc8(d, v, 59, 1, u8(a2)); if (a2 == 0) { return; } s->a194 = u16(a3 & 0xff); s->a304 = 62; fn_0004e738(d, v, 62, s16(fn_0004e7d0(d, v, (a3 & 0xff) + s->a296))); fn_0004daa4(d, v, 62, (char*)s + 1348, (char*)s + 1350); s->a1348 = u16(s->a1348 + -12); s->a1350 = u16(s->a1350 + -12); return; } }
}
