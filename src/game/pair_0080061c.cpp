#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_0080061c_g79ac; struct unk_0080061c_g79ac_0; struct S { char z0[210]; u16 a210; };
struct unk_0080061c_g79ac { unk_0080061c_g79ac_0* f_0; }; struct unk_0080061c_g79ac_0 { char pad_0[4]; float f_4; float f_8; }; struct unk_0080061c_l { u16 f_0; u16 f_2; }; extern unk_0080061c_g79ac g_0080061c_0;
extern "C" {
float fn_0008bff8(u32, u32, int); void* fn_00073a50(); void fn_0004dc64(WW*, void*, int, int, u16); void fn_0004f8e8(WW*, void*, int, int, int); void fn_0004f634(WW*, void*, int, int, u16); int fn_0004ec5c(WW*, void*, int, int, int, int); void fn_0004dd74(WW*, void*, int, int, void*, void*); int fn_0004e6c8(WW*, void*, int, short, short);

extern "C" void fn_0080061c(S* s, W* w, void* a2) { float t1; unk_0080061c_l l; if (w != 0) { void* v = w->v; WW* d = (WW*)w; t1 = fn_0008bff8((u32)(fn_00073a50()), (u32)(a2), 0); fn_0004dc64(d, v, 278, 1, u16(s16(t1 + 48.0f))); fn_0004f8e8(d, v, 280, 0, 0); fn_0004f634(d, v, 280, 0, u16(s16(t1 + 48.0f))); fn_0004ec5c(d, v, 280, 0, 16, 1); l.f_0 = 0; l.f_2 = 0; fn_0004dd74(d, v, 278, 1, (void*)(&l), (void*)(&l.f_2)); fn_0004e6c8(d, v, 275, s16((g_0080061c_0.f_0->f_4 - float(l.f_0)) * 0.5f), s16((g_0080061c_0.f_0->f_8 - float(l.f_2)) * 0.5f)); s->a210 = (u16)(0); } }
}
