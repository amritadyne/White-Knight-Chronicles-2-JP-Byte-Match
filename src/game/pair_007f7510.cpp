#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[1492]; u32 a1492; };
 
extern "C" {
void fn_00053060(WW*, void*, u32); void fn_007da36c(S*, W*);

extern "C" void fn_007f7510(S* s, W* w) { int v12; if (w != 0) { void* v = w->v; WW* d = (WW*)w; for (v12 = 0; v12 < 528; v12 += 88) { fn_00053060(d, v, FIELD(u32, v12 + s->a1492, 36)); if ((FIELD(u32, v12 + s->a1492, 76)) == 0) {  } else { fn_00053060(d, v, FIELD(u32, v12 + s->a1492, 76)); } } fn_007da36c(s, w); } }
}
