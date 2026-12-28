#include "wkc2.h"

extern "C" { static void __attribute__((noinline)) stub_0004def4(void* p0, int p1, int p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); } struct unk_0004df8c_l; struct __attribute__((aligned(16))) unk_0004df8c_l { char pad_0[12]; float f_c; };
extern "C" float fn_0004df8c(int a0, int a1, int a2) { unk_0004df8c_l l; stub_0004def4((void*)((&l)), (int)(a0), (int)(a1), (int)(a2)); return (float)(vec_extract(*(vector float*)((char*)&l + 0), 3)); } }
