#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct S1; struct unk_001029d8_a0_d0fcc; struct unk_001029d8_a1; struct S { char z0[578784]; u32 a578784; u32 a578788; char z578792[277220]; unk_001029d8_a0_d0fcc* a856012; char z856016[748]; u8 a856764; }; struct S1 { char z0[6]; u16 a6; };
struct unk_001029d8_a0_d0fcc { char pad_0[16360]; u8 f_3fe8; }; struct unk_001029d8_a1 { char pad_0[6]; u16 f_6; }; 
extern "C" {
int fn_0011f498(u32, u32, u32);

extern "C" int fn_001029d8(S* s, S1* a1) { int t0;  switch (a1->a6) { case 0: { t0 = (int)(fn_0011f498((u32)(s->a856012), (u32)(s->a578784), (u32)(s->a578788))); switch ((int)((t0 & 0xff))) { case 0:  s->a856764 = (u8)(4); return 1;  break; default:  a1->a6 = 1; return 0;  }} case 1: { if (s->a856012->f_3fe8 == 255) { return 0; } s->a856764 = (u8)(4); return 1; } default: { return 0; } }  }
}
