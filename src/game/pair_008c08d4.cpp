#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_008c08d4_gm6210; struct unk_008c08d4_gm6210_0; struct S { char z0[392]; u32 a392; };
struct unk_008c08d4_gm6210 { unk_008c08d4_gm6210_0* f_0; }; struct unk_008c08d4_gm6210_0 { u32 f_0; }; extern unk_008c08d4_gm6210 g_008c08d4_0;
extern "C" {
void fn_00bca1a0(u32, float);
static int __attribute__((noinline)) stub_008c06f4(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } static int __attribute__((noinline)) stub_008c017c(S* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" void fn_008c08d4(S* s, void* a1) { if (s->a392 == 0) { return; } fn_00bca1a0((u32)(u32(g_008c08d4_0.f_0->f_0)), 5.0f); if (s->a392 == 2) { { (stub_008c017c(s, (u32)(a1))); return; } } if (s->a392 != 1) { return; } { (stub_008c06f4(s)); return; } }
}
