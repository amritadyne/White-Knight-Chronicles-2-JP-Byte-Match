#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_006bc81c_g41f4; struct unk_006bc81c_g44bc; struct unk_006bc81c_g44b8; struct unk_006bc81c_g41f4_0; struct S { char z0[644]; u32 a644; };
struct unk_006bc81c_g41f4 { unk_006bc81c_g41f4_0* f_0; }; struct unk_006bc81c_g44bc { u32 f_0; }; struct unk_006bc81c_g44b8 { u32 f_0; }; struct unk_006bc81c_g41f4_0 { char pad_0[120]; u32 f_78; char pad_7c[4]; u32 f_80; }; extern unk_006bc81c_g41f4 g_006bc81c_0; extern unk_006bc81c_g44bc g_006bc81c_1; extern unk_006bc81c_g44b8 g_006bc81c_2;
extern "C" {
int fn_00714868(u32); int fn_0012cdd0(u32); int fn_000210fc(u32, u32); void fn_00714a28(u32);

extern "C" int fn_006bc81c(S* s) { int t0; int t1; u32 v0;  u32 r_;  v0 = u32(g_006bc81c_0.f_0->f_78); t0 = fn_00714868(s->a644); if ((t0 & 0xff) != 0) { t1 = fn_0012cdd0((int(g_006bc81c_0.f_0->f_80) + 851968) + 4064); if ((t1 & 0xff) == 0) { { r_ = (u32)(v0); goto out_; } } fn_000210fc(v0, u32(g_006bc81c_2.f_0)); fn_00714a28(s->a644); return 0; } r_ = (u32)(v0); out_: fn_000210fc((u32)r_, u32(g_006bc81c_1.f_0)); return 0;  }
}
