#include "wkc2.h"
u32 f_00a2f930(char c, u16* o) { if (!o) return 3; *o = 0; if (c & 16) *o |= 8192; if (c & 64) *o |= 16384; if (c & 128) *o |= 4096; return 0; }
// as ._Z10f_00a2f930cPt 00a2f930
