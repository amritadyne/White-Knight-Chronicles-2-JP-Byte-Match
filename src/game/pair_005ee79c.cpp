#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_005ee79c_g2344; struct unk_005ee79c_g2344_0; struct S { char z0[4072]; u32 a4072; u32 a4076; u32 a4080; u32 a4084; };
struct unk_005ee79c_g2344 { unk_005ee79c_g2344_0* f_0; }; struct unk_005ee79c_g2344_0 { char pad_0[112]; u32 f_70; }; struct unk_005ee79c_l { u32 f_0; u32 f_4; u32 f_8; u32 f_c; }; extern unk_005ee79c_g2344 g_005ee79c_0; extern char g_005ee79c_1[];
extern "C" {
int fn_00035700(u32); void fn_00035734(u32, void*, void*); int fn_000685c8(u32, int, void*, u32, u32, u32, u32); void fn_00035ad4(u32);

extern "C" s8 fn_005ee79c(S* s) { int t0; int t1; unk_005ee79c_l l; u32 v1;     if (s->a4072 != 1) { if (s->a4076 != 1) { return (s8)(-1); } } t0 = fn_00035700(s->a4080); if (t0 != 6) { return (s8)(-1); } t1 = fn_00035700(s->a4084); if (t1 != 6) { return (s8)(-1); } l.f_c = 0; l.f_4 = 0; l.f_8 = 0; l.f_0 = 0; v1 = u32(g_005ee79c_0.f_0->f_70); fn_00035734(s->a4080, &l, &l.f_8); fn_00035734(s->a4084, &l.f_4, &l.f_c); switch ((int)(v1)) { case 0:  break; default:  fn_000685c8(v1, 5, g_005ee79c_1, l.f_0, l.f_8, l.f_4, l.f_c);  break; } fn_00035ad4(s->a4080); fn_00035ad4(s->a4084); s->a4080 = -1; s->a4084 = -1; s->a4072 = 2; s->a4076 = 2; return (s8)(0);     }
}
