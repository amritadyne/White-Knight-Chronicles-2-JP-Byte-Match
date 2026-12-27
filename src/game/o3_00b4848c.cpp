extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
static inline u32 g(u32 k) { switch (k) { case 0: case 1: return 32774; case 2: return 32775; case 3: return 32776; case 4: return 32778; case 5: return 32779; } return 32774; }
u32 f_00b4848c(u32 k) { return g(k) & 32783; }
// as ._Z10f_00b4848cj 00b4848c
