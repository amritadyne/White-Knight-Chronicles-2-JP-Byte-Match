#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };

extern "C" { void* fn_0002b9a0(K, u32, int); struct unk_007e66b4_l; struct unk_007e66b4_g738c; struct unk_007e66b4_l { u64 f_0; u32 f_8; }; struct unk_007e66b4_g738c { char pad_0[12]; u32 f_c; }; struct unk_007e66b4_a0 { char pad_0[4860]; u32 f_12fc; }; extern unk_007e66b4_g738c  const g_007e66b4_0;
extern "C" void fn_007e66b4(unk_007e66b4_a0* a0, void* a1) { void* t1; int v0;  t1 = fn_0002b9a0(K((int)((int)(&g_007e66b4_0)->f_c)), (u32)((u32)((int)((u32)(a1) << 3) - (int)((u32)(a1) << 1)) & 0xfffffffe), (int)(0)); a0->f_12fc = (u32)(t1); for (v0 = 0; (u32)v0 < (u32)(a1); v0++) { FIELD(u16, (char*)t1 + (int)(v0) * 6, 0) = (u16)(-1); FIELD(u16, (char*)t1 + (int)(v0) * 6, 4) = (u16)(0); } return;  } }
