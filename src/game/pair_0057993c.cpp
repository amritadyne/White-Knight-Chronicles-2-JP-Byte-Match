#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_0057993c_a0_4; struct S { char z0[4]; unk_0057993c_a0_4* a4; char z8[16]; u32 a24; u32 a28; };
struct unk_0057993c_a0_4 { char pad_0[8]; u32 f_8; }; 
extern "C" {
int fn_00559934(u32); void* fn_0042725c(u32, u32); void* fn_005a28fc(); int fn_005608f0(u32, u32, int); void fn_005a26f4(u32, u32); void fn_005a2578(u32, u16); void fn_005a1b64(u32, float); void fn_0059a1f4(u32, int); void fn_0059f8a0(u32); int fn_00563fa4(u32, u32, int);

extern "C" void fn_0057993c(S* s) { char* t2; u32 v0; u32 v1; char* v2; float v3; v0 = (u32)(s->a4->f_8); v1 = (u32)(s->a28); v2 = (char*)(s->a24); fn_00559934((u32)(v1)); t2 = (char*)(fn_0042725c((u32)(fn_005a28fc()), (u32)(2409100719u))); v3 = float(FIELD(float, t2, 8)); if (FIELD(float, t2, 8) <= 0.0f) {  v3 = 0.10000000149011612f;  } fn_005608f0((u32)(v0), (u32)(v2), 0); fn_005a26f4((u32)(v2), (u32)(2409100719u)); fn_005a2578((u32)(v2), u16(fn_00559934((u32)(v1)))); fn_005a1b64((u32)(v2), float(v3)); fn_0059a1f4((u32)(v2), 1); fn_0059f8a0((u32)(v2)); fn_00563fa4((u32)(v0), (u32)(v2), 0); }
}
