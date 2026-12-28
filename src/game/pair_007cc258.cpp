#include "wkc2.h"
struct WW; typedef int LT; 
#define IX(i) i
struct W { char z[404]; void* v; }; struct S;  struct S { char z0[350]; u16 a350; char z352[156]; u32 a508; char z512[48]; u16 a560; u16 a562; };
 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32); void fn_0004e784(WW*, void*, u32, short);

extern "C" void fn_007cc258(S* s, W* w) { void* v = w->v; WW* d = (WW*)w; for (LT i = 0; i < 4; i++) { bool on = false; int y = s->a562; if ((short)s->a350 == i) { on = true; y += 20; } else if ((short)s->a560 == i) y += 20; fn_0004dfc8(d, v, fn_00048e64(d, 523, 890) + IX(i), 1, on); fn_0004dfc8(d, v, fn_00048e64(d, 807, 890) + IX(i), 1, on); fn_0004e784(d, v, s->a508 + i, s16(y)); } }
}
