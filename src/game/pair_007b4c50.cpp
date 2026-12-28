#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4(); virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9(); virtual void vf10(); virtual void vf11(); virtual void vf12(); virtual void vf13(); virtual void vf14(); virtual void* vf15(void); char z4[192]; u32 a196; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);

struct FF2 { u16 z; short f2; };
extern "C" void fn_007b4c50(S* s, W* w) { char* t0; LT v1; bool v15; LT v16; bool v30; void* v = w->v; WW* d = (WW*)w; t0 = (char*)(s->vf15()); if (s->a196 != 0) { if (s->a196 != 1) { return; } for (v1 = (int)(0); v1 < 13; v1++) { v15 = (bool)(((FF2*)t0)->f2 == v1); fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 2438, 860) + IX(v1)), 1, v15); } return; } for (v16 = (int)(0); v16 < 13; v16++) { v30 = (bool)(((FF2*)t0)->f2 == v16); fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 2390, 860) + IX(v16)), 1, v30); } }
}
