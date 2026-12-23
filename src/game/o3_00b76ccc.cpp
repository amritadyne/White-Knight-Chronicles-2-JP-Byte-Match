extern "C" void stub_any();
#include "wkc2.h"
u32 f_00b76ccc(bool n, int a, int b) { u32 r = n ? 0x10000 : 128; if (a) r = (r + 4095) & ~4095; if (!b) r = (r + 127) & ~127; return r; }
// as ._Z10f_00b76cccbii 00b76ccc
