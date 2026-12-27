#include "wkc2.h"
int f_00a7995c(const u32* p) { union { double d; u32 w[2]; u64 u; } v; v.w[0] = -1; v.w[1] = *p; if (*p & 0x20000000) v.w[1] |= 0x400; __asm__ volatile ("mtfsf 255,%0" : : "f"(v.d)); return 0; }
// as ._Z10f_00a7995cPKj 00a7995c
