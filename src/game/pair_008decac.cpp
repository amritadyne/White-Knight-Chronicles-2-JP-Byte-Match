#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_008decac_gm5be0; struct unk_008decac_gm5be0_0; struct S { char z0[4420]; u32 a4420; u32 a4424; u32 a4428; u32 a4432; };
struct unk_008decac_gm5be0 { unk_008decac_gm5be0_0* f_0; }; struct unk_008decac_gm5be0_0 { char pad_0[112]; u32 f_70; }; struct unk_008decac_l { u32 f_0; u32 f_4; u32 f_8; u32 f_c; }; extern unk_008decac_gm5be0 g_008decac_0; extern char g_008decac_1[];
extern "C" {
int fn_00bc8ac0(u32); void fn_00bc8ad0(u32, void*, void*); int fn_00bc9270(u32, int, void*, u32, u32, u32, u32); void fn_00bc8a50(u32);

extern "C" s8 fn_008decac(S* s) { int t0; int t1; unk_008decac_l l; u32 v1;     if (s->a4420 != 1) { if (s->a4424 != 1) { return (s8)(-1); } } t0 = fn_00bc8ac0(s->a4428); if (t0 != 6) { return (s8)(-1); } t1 = fn_00bc8ac0(s->a4432); if (t1 != 6) { return (s8)(-1); } l.f_c = 0; l.f_4 = 0; l.f_8 = 0; l.f_0 = 0; v1 = u32(g_008decac_0.f_0->f_70); fn_00bc8ad0(s->a4428, &l, &l.f_8); fn_00bc8ad0(s->a4432, &l.f_4, &l.f_c); switch ((int)(v1)) { case 0:  break; default:  fn_00bc9270(v1, 4, g_008decac_1, l.f_0, l.f_8, l.f_4, l.f_c);  break; } fn_00bc8a50(s->a4428); fn_00bc8a50(s->a4432); s->a4428 = -1; s->a4432 = -1; s->a4420 = 2; s->a4424 = 2; return (s8)(0);     }
}
