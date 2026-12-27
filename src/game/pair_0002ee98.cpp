#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct S1; struct unk_0002ee98_a1; struct S { char z0[112]; u32 a112; u32 a116; u32 a120; u32 a124; }; struct S1 { u32 a0; };
struct unk_0002ee98_a1 { u32 f_0; }; 
extern "C" {


extern "C" int fn_0002ee98(S* s, S1* a1, int a2) { u32 v1; u32 v3; if (a2 >= 0) { if (a1 != 0) { s->a112 = s->a112 + a2; if ((a1->a0 >> 4) >= s->a116) { if ((a1->a0 >> 4) != s->a116) { v1 = a1->a0 >> 4; s->a120 = 0; } else { v1 = a1->a0 >> 4; s->a120 = s->a120 + 1; } s->a116 = v1; s->a124 = (a1->a0 >> 1) & 0x7; return 0; } } return 0; } s->a112 = a2 + s->a112; if (s->a112 != 0) { return 0; } s->a120 = s->a112; s->a116 = s->a112; s->a124 = s->a112; return 0; }
}
