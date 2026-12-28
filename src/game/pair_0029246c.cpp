#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_0029246c_gm3030; struct unk_0029246c_gm3030_0; struct S { char z0[188]; u32 a188; };
struct unk_0029246c_gm3030 { unk_0029246c_gm3030_0* f_0; }; struct unk_0029246c_gm3030_0 { u32 f_0; }; extern unk_0029246c_gm3030 g_0029246c_0;
extern "C" {
int fn_002804bc(void*, int); void fn_002a7378(u32, u16, int); int fn_00189ed4(u32); void* fn_002e9830(u32); int fn_00419968(int);
static int __attribute__((noinline)) stub_00291750(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } static void __attribute__((noinline)) stub_00292440(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_0029246c(S* s, int a1) { int t0; if (a1 != 0) { t0 = (int)(stub_00291750(s)); if ((t0 & 0xff) != 0) { return; } stub_00292440(s); fn_002804bc((void*)((char*)s + 128), 1); fn_002a7378(2140713497, u16(fn_00189ed4((u32)(fn_002e9830((u32)(u32(g_0029246c_0.f_0->f_0)))))), (int)(s->a188)); { (fn_00419968(1)); return; } } { (fn_002804bc((void*)((char*)s + 128), 0)); return; } }
}
