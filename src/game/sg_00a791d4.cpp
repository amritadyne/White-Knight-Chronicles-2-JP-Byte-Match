#include "wkc2.h"
short f_00a791d4(u16* p) { if ((p[0] & 0x7f80) == 0x7f80) return (short)((p[0] & 0x7f) != 0 || p[1] != 0 ? 2 : 1); else if ((p[0] & ~0x8000) != 0 || p[1] != 0) return -1; else return 0; }
// as ._Z10f_00a791d4Pt 00a791d4
