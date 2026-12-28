#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00a00fdc_gm2da0; struct S { u32 a0; FLT a4; char z5[35]; u32 a40; };
struct unk_00a00fdc_gm2da0 { char pad_0[4]; u32 f_4; }; extern char g_00a00fdc_0[]; extern unk_00a00fdc_gm2da0 g_00a00fdc_1; extern char g_00a00fdc_2[]; extern char g_00a00fdc_3[];
extern "C" {
void* fn_009c2518(int); void fn_009c0244(u32, void*); void fn_009c0200(u32, void*); void fn_009c2788(u32, void*, int); void fn_009c430c(u32); void fn_009c0024(u32, int); void fn_009c0368(u32); int fn_009c6a88(u32, int, void*); void fn_009c0590(u32, void*); int fn_009c03e4(u32, int);
extern "C" static void __attribute__((noinline)) stub_00a00ee4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" void fn_00a00fdc(S* s) { char* t1; int t10; u64 v0; int v1; stub_00a00ee4(s); s->a40 = (u32)(0); t1 = (char*)(fn_009c2518(128)); s->a0 = (u32)(t1); if (t1 != 0) { fn_009c0244((u32)(t1), (void*)(g_00a00fdc_0)); v0 = (s->a0); g_00a00fdc_1.f_4 = 0; fn_009c0200(v0, (void*)(g_00a00fdc_2)); fn_009c2788((u32)(s->a0), (void*)(g_00a00fdc_3), 0); fn_009c430c((u32)(s->a0)); fn_009c0024((u32)(s->a0), 1); fn_009c0368((u32)(s->a0)); fn_009c6a88((u32)(s->a0), -1, (void*)((char*)s + 28)); fn_009c0590((u32)(s->a0), (void*)((char*)s + 28)); v1 = (int)(t10); t10 = (int)(fn_009c03e4((u32)(s->a0), 1)); s->a4 = (u8)(0); } else { v1 = (int)(t1); } return; }
}
