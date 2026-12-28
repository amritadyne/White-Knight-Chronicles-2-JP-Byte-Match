#include "wkc2.h"

extern "C" { int fn_00bc8e30(void*, u32, int, float); float fn_00bc8fc0(void*, u32, int); struct unk_008f7e2c_a0 { char pad_0[344]; u8 f_158; char pad_159[10471]; float f_2a40; };
extern "C" void fn_008f7e2c(unk_008f7e2c_a0* a0, float f0) { float qf0_ = f0; float t0; int t1; u32 v0; v0 = (u32)(((u32*)(&a0->f_158))[101]); t0 = fn_00bc8fc0((void*)((&a0->f_158)), (u32)(v0), (int)(376)); if (t0 == 1.0f) { if (a0->f_2a40 < 3.0f) { a0->f_2a40 = qf0_ + a0->f_2a40; if (a0->f_2a40 >= 3.0f) { t1 = fn_00bc8e30((void*)((&a0->f_158)), (u32)(v0), (int)(376), (float)(2.0f)); } } } } }
