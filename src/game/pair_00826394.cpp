#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_00826394_a0_2c; struct unk_00826394_a3; struct unk_00826394_a0_2c_1110; struct S { char z0[44]; unk_00826394_a0_2c* a44; char z48[96]; FLT a144; }; struct S3 { char z0[4]; u32 a4; };
struct unk_00826394_a0_2c { char pad_0[4368]; unk_00826394_a0_2c_1110* f_1110; char pad_1114[109]; u8 f_1181; char pad_1182[158]; u8 f_1220; }; struct unk_00826394_a3 { char pad_0[4]; u32 f_4; }; struct unk_00826394_a0_2c_1110 { char pad_0[192]; u32 f_c0; }; 
extern "C" {
int fn_00bc8120(u32, u32, int); int fn_00bc8130(u32, u32, int);
static void __attribute__((noinline)) stub_0082628c(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" int fn_00826394(S* s, int a1, void* a2, S3* a3) { unk_00826394_a0_2c* v0; u64 v1; if (a2 != 0) { if (s->a144 != 0) { if (s->a44->f_1220 != 0) { s->a44->f_1110->f_c0 = 3; } else { s->a44->f_1110->f_c0 = 2; } fn_00bc8120((u32)(s->a44), (u32)(a3->a4), 0); return 1; } v0 = (unk_00826394_a0_2c*)(s->a44); v1 = (a3->a4); v0->f_1181 = 1; fn_00bc8130((u32)(v0), v1, 3); stub_0082628c(s, (u32)(a2)); return 1; } return 1; }
}
