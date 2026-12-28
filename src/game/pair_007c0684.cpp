#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_007c0684_g6cd8; struct unk_007c0684_g6cd8_0; struct S { char z0[36]; u32 a36; char z40[14]; u16 a54; char z56[108]; u32 a164; char z168[144]; bool a312; char z313[7]; u16 a320; char z322[6]; FLT a328; FLT a329; };
struct unk_007c0684_g6cd8 { unk_007c0684_g6cd8_0* f_0; }; struct unk_007c0684_g6cd8_0 { char pad_0[128]; u32 f_80; }; extern unk_007c0684_g6cd8 g_007c0684_0;
extern "C" {
void fn_006ab808(u32); bool fn_000f9878(u32);
extern "C" static void __attribute__((noinline)) stub_007bfed4(S* p0, u32 p1, short p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" void fn_007c0684(S* s, void* a1) { if (s->a328 == 0 && s->a320 != 1000) { fn_006ab808(s->a36); s->a328 = 1; if (s->a320 == 480) s->a329 = 1; } if (s->a312 && !fn_000f9878(g_007c0684_0.f_0->f_80)) { s->a312 = 0; fn_006ab808(s->a36); } stub_007bfed4(s, (u32)a1, s->a54); if (s->a329) s->a164 |= 32; } }