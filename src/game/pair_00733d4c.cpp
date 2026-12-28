#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_00733d4c_g5950; struct unk_00733d4c_g5944; struct unk_00733d4c_g5944_0; struct S { virtual void vf0(); virtual void vf1(); virtual void vf2(); virtual void vf3(); virtual void vf4(); virtual void vf5(); virtual void vf6(); virtual void vf7(); virtual void vf8(); virtual void vf9(); virtual void vf10(); virtual void vf11(); virtual void vf12(); virtual void vf13(); virtual void vf14(); virtual void* vf15(void); char z4[1176]; u32 a1180; char z1184[388]; u32 a1572; char z1576[478]; FLT a2054; FLT a2055; char z2056[688]; u32 a2744; };
struct unk_00733d4c_g5950 { char pad_0[124]; u32 f_7c; }; struct unk_00733d4c_g5944 { unk_00733d4c_g5944_0* f_0; }; struct unk_00733d4c_g5944_0 { char pad_0[128]; u32 f_80; }; struct unk_00733d4c_l { u32 f_0; u32 f_4; u32 f_8; u16 f_c; char pad_e[2]; u32 f_10; }; extern unk_00733d4c_g5950 g_00733d4c_0; extern unk_00733d4c_g5944 g_00733d4c_1;
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); void fn_006c983c(u32, u32); void* fn_006ae4f0(u32, u32); void fn_006bc26c(u32); int fn_006bd214(u32); int fn_006bb7dc(u32); int fn_000fb420(u32, void*);

struct FF2 { u16 z; short f2; };
extern "C" void fn_00733d4c(S* s, W* w) { char* t0; unk_00733d4c_l l; u32 v1; u32 v2; void* v = w->v; WW* d = (WW*)w; t0 = (char*)(s->vf15()); fn_0004dfc8(d, v, (u32)(s->a1572), 1, 0); v1 = (u32)(s->a1180); fn_006c983c((u32)(v1), (u32)(fn_006ae4f0((u32)(v1), (u32)(u32(g_00733d4c_0.f_7c))))); fn_006bc26c((u32)(s->a1180)); l.f_0 = ((FF2*)t0)->f2; v2 = (u32)(u32(g_00733d4c_1.f_0->f_80)); l.f_4 = fn_006bd214((u32)(s->a1180)); l.f_8 = fn_006bb7dc((u32)(s->a1180)); l.f_c = 27; l.f_10 = 31915; fn_000fb420((u32)(v2), (void*)(&l)); s->a2744 = (u32)(s->a2744 | 0x1); s->a2054 = (u8)(0); s->a2055 = (u8)(0); }
}
