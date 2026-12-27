#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_0092effc_gm4be0; struct unk_0092effc_a0_24; struct S { char z0[36]; unk_0092effc_a0_24* a36; };
struct unk_0092effc_gm4be0 { float f_0; }; struct unk_0092effc_a0_24 { char pad_0[5372]; u32 f_14fc; }; extern unk_0092effc_gm4be0 g_0092effc_0;
extern "C" {
int fn_00bc8c60(WW*, S*); void fn_00bc97e0(WW*, void*, int, void*, void*, void*, float); void fn_00bc8d90(WW*, void*, int, float, float, float, int); int fn_00bc8150(WW*, void*, int);

extern "C" int fn_0092effc(S* s, int a1, W* w) { int t0; int t3; s->a36->f_14fc = 2; if (w != 0) { void* v = w->v; WW* d = (WW*)w; t0 = fn_00bc8c60(d, s); if ((t0 & 0xff) != 0) { fn_00bc97e0(d, v, 11, (char*)s + 192, (char*)s + 186, (char*)s + 188, 0.0f); fn_00bc8d90(d, v, 11, 0.0f, 1.0f, float(g_0092effc_0.f_0 + g_0092effc_0.f_0), 1); return 2; } t3 = fn_00bc8150(d, v, 11); if ((t3 & 0xff) == 0) { return 3; } } return 2; }
}
