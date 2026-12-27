#include "wkc2.h"
#define WW W
 typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4(); virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9(); virtual void vf10(); virtual void vf11(); virtual void vf12(); virtual void vf13(); virtual void vf14(); virtual void* vf15(void); char z4[344]; u32 a348; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32);

struct FF { u16 z; short f2; };
extern "C" void fn_0079c44c(S* s, W* w) { char* t0; LT v1; bool v15; LT v16; bool v30; void* v = w->v; WW* d = (WW*)w; t0 = (char*)(s->vf15()); if (s->a348 != 0) { if (s->a348 != 2) { if (s->a348 != 1) { return; } fn_0004dfc8(d, v, 2550, 1, 0); fn_0004dfc8(d, v, 2562, 1, 0); if ((((FF*)t0)->f2) != 0) { if ((((FF*)t0)->f2) != 1) { return; } fn_0004dfc8(d, v, 2562, 1, 1); return; } fn_0004dfc8(d, v, 2550, 1, 1); return; } for (s64 i = 0; i < 7; i++) { u32 k = i; bool on = k == ((FF*)t0)->f2; fn_0004dfc8(d, v, k + fn_00048e64(d, 2587, 180), 1, on); } return; } for (v16 = (int)(0); v16 < 6; v16++) { v30 = (bool)(((FF*)t0)->f2 == v16); fn_0004dfc8(d, v, (u32)(fn_00048e64(d, 2483, 180) + IX(v16)), 1, v30); } }
}
