#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_008c5718_gm60e0; struct S { u32 a0; u16 a4; u16 a6; char z8[8]; u32 a16; };
struct unk_008c5718_gm60e0 { char pad_0[4]; void* f_4; }; extern unk_008c5718_gm60e0 g_008c5718_0; extern char g_008c5718_1[]; extern char g_008c5718_2[];
extern "C" {
int fn_00bcafa0(void*); int fn_00bcafb0(void*, void*); int fn_00bcafc0(void*, u32, int); int fn_00bcafd0(void*); void fn_00bc9690(u32, u16, int, void*);
extern "C" static void __attribute__((noinline)) stub_008c5564(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_008c5718(S* s, void* a1, u32 a2) { char l[2096] __attribute__((aligned(8))); if (a1 != 0) { if (a2 == 0) { return 0; } stub_008c5564(s); g_008c5718_0.f_4 = s; fn_00bcafa0((void*)(&l)); fn_00bcafb0((void*)(&l), (void*)(g_008c5718_1)); fn_00bcafc0((void*)(&l), (u32)(a1), (int)(a2)); fn_00bcafd0((void*)(&l)); if (s->a6 > 1) { fn_00bc9690((u32)(s->a0), u16(s->a4), 440, (void*)(g_008c5718_2)); } s->a16 = (u32)(s->a16 | 0x80000000); return 1; } return 0; }
}
