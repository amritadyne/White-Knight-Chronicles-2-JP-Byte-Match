#include "wkc2.h"
int f(u32* p) { union { double d; u64 u; } v; __asm__ volatile ("mffs %0" : "=f"(v.d)); *p = v.u; return 0; }
// as ._Z1fPj 00a79998
