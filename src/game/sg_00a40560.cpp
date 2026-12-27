#include "wkc2.h"
u32 f_00a40560(const u8* p, u32* o) { if (!p || !o) return 2; *o = (u32)*p++ << 24; *o |= (u32)*p++ << 16; *o |= (u32)*p++ << 8; *o |= *p; return 0; }
// as ._Z10f_00a40560PKhPj 00a40560
