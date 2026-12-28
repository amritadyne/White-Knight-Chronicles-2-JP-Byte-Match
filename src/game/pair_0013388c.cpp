#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; }; struct S1; struct unk_0013388c_a1_1ec; struct unk_0013388c_a1_240; struct unk_0013388c_a1; struct S1 { char z0[492]; unk_0013388c_a1_1ec* a492; u32 a496; char z500[76]; unk_0013388c_a1_240* a576; };
struct unk_0013388c_a1_1ec { u32 f_0; }; struct unk_0013388c_a1_240 { u32 f_0; }; struct unk_0013388c_a1 { char pad_0[492]; unk_0013388c_a1_1ec* f_1ec; u32 f_1f0; char pad_1f4[76]; unk_0013388c_a1_240* f_240; }; 
extern "C" {

extern "C" static int __attribute__((noinline)) stub_00133510(u32 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" void fn_0013388c(S* s, S1* a1, int a2) { int v13; u32 v26;  if (a1 != 0) { if (a1->a492 != 0) { stub_00133510(a1->a492->f_0); a1->a492 = 0; a1->a496 = 0;  } if (a2 == 0) { if (a1->a576 != 0) {  v13 = a1->a576->f_0 + 28; for (;;) { if (FIELD(u32, v13, 0) != 0) { v26 = FIELD(u32, FIELD(u32, v13, 0), 0); } else { v26 = FIELD(u32, v13 + -28, 0); } if (v26 == 0) { break; } switch ((int)(FIELD(u32, v13, 0))) { case 0:  break; default:  stub_00133510(FIELD(u32, FIELD(u32, v13, 0), 0));   break; } if ((FIELD(u32, v13 + -4, 0)) != 0) { stub_00133510(FIELD(u32, FIELD(u32, v13 + -4, 0), 0));  }  v13 = v13 + 32; } stub_00133510(a1->a576->f_0); } a1->a576 = 0; } }  }
}
