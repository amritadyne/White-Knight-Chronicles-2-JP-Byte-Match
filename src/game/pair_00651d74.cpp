#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_00651d74_a3; struct S { char z0[36]; u32 a36; char z40[322]; u16 a362; char z364[26]; u16 a390; }; struct S3 { char z0[4]; u32 a4; };
struct unk_00651d74_a3 { char pad_0[4]; u32 f_4; }; 
extern "C" {
void fn_0004fe48(WW*, void*, int); void fn_0004dfc8(WW*, void*, u32, int, bool); u32 fn_00048e64(WW*, int, u32); void fn_005ebd68(u32, u8, int, int, int); int fn_005f2ac8(u32, u32, int);
static int __attribute__((noinline)) stub_0064ce70(S* p0, W* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" int fn_00651d74(S* s, int a1, W* w, S3* a3) { int t16; LT v13; if (w != 0) { WW* d = (WW*)w; void* v = w->v; if (s->a362 > 1) { fn_0004fe48(d, v, 290); fn_0004dfc8(d, v, 290, 1, 0); fn_0004dfc8(d, v, fn_00048e64(d, 921, 1000), 1, 0); fn_0004dfc8(d, v, 58, 1, 1); fn_0004dfc8(d, v, 57, 1, 1); fn_0004dfc8(d, v, 662, 1, 1); } for (v13 = 0; v13 < s->a390; v13++) { fn_005ebd68(s->a36, u8(v13), 0, 0, 0); fn_0004dfc8(d, v, fn_00048e64(d, 94, v13 + 500), 1, 0); fn_0004dfc8(d, v, fn_00048e64(d, 328, v13 + 500), 1, 0); fn_0004dfc8(d, v, fn_00048e64(d, 785, v13 + 500), 1, 0); fn_0004dfc8(d, v, fn_00048e64(d, 92, v13 + 500), 1, 0); } t16 = stub_0064ce70(s, w); if ((t16 & 0xff) == 0) { return 1; } fn_005f2ac8(s->a36, a3->a4, 2); return 1; } return 2; }
}
