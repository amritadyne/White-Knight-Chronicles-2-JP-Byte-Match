#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };

extern "C" { int fn_0002b9a0(K, u32, int); struct unk_007e65f8_l; struct unk_007e65f8_g738c; struct unk_007e65f8_l { u64 f_0; u32 f_8; }; struct unk_007e65f8_g738c { char pad_0[12]; u32 f_c; }; struct unk_007e65f8_a0 { char pad_0[4868]; u32 f_1304; }; extern unk_007e65f8_g738c  const g_007e65f8_0;
extern "C" void fn_007e65f8(unk_007e65f8_a0* a0, void* a1) { int t1; int v0; void* v2;  t1 = fn_0002b9a0(K((int)((int)(&g_007e65f8_0)->f_c)), (u32)((u32)((int)((u32)(a1) << 4) - (int)((u32)(a1) << 2)) & 0xfffffffc), (int)(0)); a0->f_1304 = (u32)(t1); for (v0 = 0; (u32)v0 < (u32)(a1); v0++) { v2 = (void*)((char*)a0->f_1304 + (int)(v0) * 12); FIELD(u32, v2, 0) = (u32)(0); FIELD(u32, v2, 4) = (u32)(0); FIELD(u8, v2, 8) = (u8)(0); FIELD(u8, v2, 9) = (u8)(0); FIELD(u8, v2, 10) = (u8)(0); } return;  } }
