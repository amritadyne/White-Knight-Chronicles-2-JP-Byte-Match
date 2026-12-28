#include "wkc2.h"
struct S { char p[272]; char o[4008]; u32 a4280, a4284, a4288, a4292, w[3], a4308; int a4312, a4316, a4320, a4324, a4328; u16 a4332; char w2[6]; bool a4340; char w3[1019]; u64 z : 32; u64 b1 : 1; u64 b2 : 1; u64 b3 : 1; u64 b4 : 1; u64 b5 : 2; u64 b6 : 1; u64 b7 : 1; u64 y : 8; u64 a5366 : 16; u16 a5368; char w4[6]; bool a5376, a5377; }; extern "C" { extern const char g_0092c6a0_0[]; void fn_00bc8b20(void*); int fn_00bc8b80(S*, const char*, int); } extern "C" static void __attribute__((noinline)) stub_0092bf9c(S* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" int fn_0092c6a0(S* s) { u8 z_ = 0; s->a4288 = z_; s->a4292 = z_; s->a4280 = z_; fn_00bc8b20(s->o); s->a4332 = 0; s->a4340 = 0; s->b1 = 0; s->a4312 = 2; s->a5376 = 0; s->a4280 = 0; s->a4284 = 0; s->b2 = 0; s->a4308 = 0; s->b3 = 1; s->b6 = 0; s->a5368 = 0; s->a5377 = 0; fn_00bc8b80(s, g_0092c6a0_0, 46); s->b4 = 0; s->b7 = 0; stub_0092bf9c(s, 0, 1); stub_0092bf9c(s, 1, 1); s->a4316 = 512; ((u16*)s)[2683] = 0; int k_ = -1; s->a4320 = k_; s->a4324 = k_; s->a4328 = k_; return 0; }
}
