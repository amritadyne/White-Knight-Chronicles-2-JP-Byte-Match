#include "wkc2.h"
u32 f(const u8* p, u32* o) { if (!p || !o) return 2; *o = (u32)*p++ << 24; *o |= (u32)*p++ << 16; *o |= (u32)*p++ << 8; *o |= *p; return 0; }
// as ._Z1fPKhPj 00a40560
