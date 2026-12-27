#include "wkc2.h"
int f_00a79998(u32* p) { union { double d; u64 u; } v; __asm__ ("mffs %0" : "=f"(v.d)); *p = v.u; return 0; }
// as ._Z10f_00a79998Pj 00a79998
