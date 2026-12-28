#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; }; struct S2; struct S3; struct unk_0023a83c_gm4178; struct unk_0023a83c_a2; struct unk_0023a83c_a3; struct unk_0023a83c_gm4178_0; struct S2 { u32 a0; }; struct S3 { u32 a0; };
struct unk_0023a83c_gm4178 { unk_0023a83c_gm4178_0* f_0; }; struct unk_0023a83c_a2 { u32 f_0; }; struct unk_0023a83c_a3 { u32 f_0; }; struct unk_0023a83c_gm4178_0 { char pad_0[4]; u32 f_4; }; extern unk_0023a83c_gm4178 g_0023a83c_0;
extern "C" {
int fn_00189ed4(u32); void* fn_001684d8(u32, u32);
static int __attribute__((noinline)) stub_00238ffc(S* p0, u16 p1, u32 p2, u32 p3, u32 p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" int fn_0023a83c(S* s, void* a1, S2* a2, S3* a3, void* a4) { int t0; int t2; if (({ bool c_ = a1 == 0; c_; })) { return 0; } t0 = (int)(fn_00189ed4((u32)(a1))); if ((u16)t0 == 255) { t2 = (int)(fn_001684d8((u32)(u32(g_0023a83c_0.f_0->f_4)), (u32)(a1))); if (t2 == 0) { return 0; } a2->a0 = t2; a3->a0 = 0; return 1; } return (stub_00238ffc(s, u16(t0), (u32)(a2), (u32)(a3), (u32)(a4)) & 0xff); }
}
