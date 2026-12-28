#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_0099dfb0_gm3998; struct S { char z0[68]; u32 a68; };
struct unk_0099dfb0_gm3998 { char pad_0[12]; u32 f_c; }; extern unk_0099dfb0_gm3998 g_0099dfb0_0;
extern "C" {
u32 fn_00bc8710(void*); void* fn_00bcd3a0(u32, u32, int, int); void fn_00bc80a0(u32, int, u32); int fn_00bc8580(u32, void*, u32);
static void __attribute__((noinline)) stub_0099d7d0(u32 p0, u32 p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" void* fn_0099dfb0(S* s, void* v, int a2) { u32 t0; char* t1; char* v0; if (v != 0) { t0 = (u32)(fn_00bc8710(v)); t1 = (char*)(fn_00bcd3a0((u32)(s->a68), (u32)((char*)t0 + 1), 16, 0)); if (t1 != 0) { fn_00bc80a0((u32)(t1), 0, (u32)((char*)t0 + 1)); fn_00bc8580((u32)(t1), v, (u32)((char*)t0 + 1)); stub_0099d7d0((u32)(u32(g_0099dfb0_0.f_c)), (u32)((char*)t0 + 17), 0); return (void*)(t1); } v0 = (char*)(g_0099dfb0_0.f_c); FIELD(u8, v0, 76) = 6; return 0; } return 0; }
}
