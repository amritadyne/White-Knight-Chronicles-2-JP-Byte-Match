#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4(); virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9(); virtual void vf10(); virtual void vf11(); virtual void vf12(); virtual void vf13(); virtual void vf14(); virtual void* vf15(void); char z4[572]; u32 a576; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);

struct FF2 { u16 z; short f2; };
extern "C" void fn_007afca0(S* s, W* w) { char* t0; LT v1; void* v = w->v; WW* d = (WW*)w; t0 = (char*)(s->vf15()); if (s->a576 != 0) { if (s->a576 != 1) { if (s->a576 != 2) { if (s->a576 != 3) { return; } fn_0004dfc8(d, v, 2236, 1, 0); if ((FIELD(u16, t0, 2)) != 0) { return; } fn_0004dfc8(d, v, 2236, 1, 1); return; } fn_0004dfc8(d, v, 2222, 1, 0); if ((FIELD(u16, t0, 2)) != 0) { return; } fn_0004dfc8(d, v, 2222, 1, 1); return; } for (v1 = (int)(0); v1 < 2; v1++) { fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 2198, 880) + IX(v1)), 1, 0); } if ((FIELD(u16, t0, 2)) == 2) { return; } fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 2198, 880) + (((FF2*)t0)->f2)), 1, 1); return; } fn_0004dfc8(d, v, 2250, 1, 0); fn_0004dfc8(d, v, 2367, 1, 0); if ((((FF2*)t0)->f2) != 0) { if ((((FF2*)t0)->f2) != 1) { return; } fn_0004dfc8(d, v, 2367, 1, 1); return; } fn_0004dfc8(d, v, 2250, 1, 1); }
}
