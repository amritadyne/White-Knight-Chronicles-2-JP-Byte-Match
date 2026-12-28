#include "wkc2.h"
// the function starts at 8 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n");
struct Bf { u32 a : 4, b : 4, c : 8, d : 16; };
struct De { u32 w0; u16 h4; u8 b6, b7; u8 c8, c9, c10; u32 w12; union { Bf f; u32 w16; }; u32 w20; u16 h24; u8 b26; u32 w28; float f32; De(); };
De::De() { *(u32*)&c8 = 0; *(u32*)&h24 = 0; b7 = 2; f32 = 1.0f; h4 = 7808; w0 = 0; w12 = 0; w16 = 0; w20 = 0; w28 = 0; c8 = 1; c9 = 1; c10 = 1; h24 = 1; f.c = 7; b26 = 1; f.d = 0; *(u32*)&h4 = 0; b6 = 6; w16 |= 0x70000000; }
// as ._ZN2DeC1Ev 00b5b528
