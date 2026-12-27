#include "wkc2.h"
short f_00a78f80(u16* p) { if ((p[0] & 0x7ff0) == 0x7ff0) return (short)((p[0] & 0xf) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0 ? 2 : 1); else if ((p[0] & ~0x8000) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0) return -1; else return 0; }
// as ._Z10f_00a78f80Pt 00a78f80
