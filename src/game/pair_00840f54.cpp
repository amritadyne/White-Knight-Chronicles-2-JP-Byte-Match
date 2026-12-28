#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00840f54_gm7ad0; struct unk_00840f54_gm7ad0_0; struct S { char z0[4384]; u32 a4384; u32 a4388; u32 a4392; u32 a4396; char z4400[112]; u32 a4512; void* a4516; u64 a4520; /* overlap 4524 u32 */ };
struct unk_00840f54_gm7ad0 { unk_00840f54_gm7ad0_0* f_0; }; struct unk_00840f54_gm7ad0_0 { char pad_0[96]; u32 f_60; char pad_64[12]; void* f_70; }; extern unk_00840f54_gm7ad0 g_00840f54_0; extern char g_00840f54_1[];
extern "C" {
int fn_00bc8ff0(void*, int); int fn_00bc8a40(void*); int fn_0082a01c(u32, u32, int); void fn_00bc9010(u32, void*); u32 fn_00bc9000(u32, int);
static int __attribute__((noinline)) stub_0083ec74(S* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } static void __attribute__((noinline)) stub_008402b0(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_00840f54(S* s) { if (int(g_00840f54_0.f_0->f_70) != 0) { fn_00bc8ff0((void*)(g_00840f54_0.f_0->f_70), 1); } fn_00bc8a40((void*)((char*)s + 304)); s->a4396 = (u32)(0); s->a4392 = (u32)(0); if (s->a4516 != 0) { fn_0082a01c((u32)(s->a4516), (u32)(FLD(u32, s, 4524) + 1), 0); s->a4516 = (void*)((0)); } if (s->a4512 != 0) { stub_0083ec74(s, 1); } s->a4520 = (u64)(s->a4520 & 0xdfffffffffffffffULL); stub_008402b0(s); fn_00bc9010((u32)(fn_00bc9000((u32)(u32(g_00840f54_0.f_0->f_60)), 5)), (void*)(g_00840f54_1)); s->a4388 = (u32)(s->a4384); s->a4384 = (u32)(0); return 1; }
}
