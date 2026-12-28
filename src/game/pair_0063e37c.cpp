#include "wkc2.h"
#define WW W
 typedef int LT; struct W { char z[404]; void* v; }; struct S; struct unk_0063e37c_g30a4; struct S { char z0[324]; u32 a324; char z328[124]; u16 a452; char z454[36]; u16 a490; u32 a492; };
struct unk_0063e37c_g30a4 { float f_0; }; extern unk_0063e37c_g30a4 g_0063e37c_0;
extern "C" {
void fn_0004fe94(WW*, void*, u32, float); void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32); int fn_0004fb3c(WW*, void*, int, float, float, float, int);
static void __attribute__((noinline)) stub_0063d350(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_0063e37c(S* s, W* w) { LT v12; if (w != 0) { void* v = w->v; WW* d = (WW*)w; fn_0004fe94(d, v, s->a324, 0.0f); s->a492 = 0; fn_0004dfc8(d, v, 197, 1, 0); for (v12 = 0; v12 < s->a490; v12++) { fn_0004dfc8(d, v, fn_00048e64(d, 92, v12 + 300), 1, 0); } if (s->a452 > 1) { fn_0004dfc8(d, v, fn_00048e64(d, 921, 800), 1, 1); fn_0004dfc8(d, v, 290, 1, 1); fn_0004fb3c(d, v, 290, 0.0f, 1.0f, float(g_0063e37c_0.f_0), 4); } stub_0063d350(s); return; } }
}
