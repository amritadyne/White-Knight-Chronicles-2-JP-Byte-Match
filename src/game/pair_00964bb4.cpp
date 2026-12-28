#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct unk_00964bb4_a0_1c; struct S { char z0[28]; unk_00964bb4_a0_1c* a28; };
struct unk_00964bb4_a0_1c { char pad_0[4]; u32 f_4; u32 f_8; }; 
extern "C" {
int fn_00bc97a0(u32, u32);

extern "C" void* fn_00964bb4(S* s, void* a1) { int t0; unk_00964bb4_a0_1c* v0; u32 v1; u64 v3; LT v13;   v0 = (unk_00964bb4_a0_1c*)(s->a28); if (a1 == 0) { return 0; } switch ((int)(v0)) { case 0:  return 0;  break; } if (({ int y_ = v0->f_8; y_; }) <= 0) { return 0; } v1 = (u32)(v0->f_8); v3 = (v0->f_4); v13 = (int)(0);             for (;;) { if ((void*)(v3) != 0) { t0 = (int)(fn_00bc97a0(v3, (u32)(a1))); if (t0 == 0) { return (void*)(v3); }             } v13 = (int)(v13 + 1); v3 = (v3 + 116);             if (v1 == v13) { break; } } return 0;   }
}
