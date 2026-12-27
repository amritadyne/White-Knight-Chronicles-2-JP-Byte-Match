#include "wkc2.h"
u32 f(const u8* p, u32* o) { if (!p || !o) return 2; *o = *p++; *o |= (u32)*p++ << 8; *o |= (u32)*p++ << 16; *o |= (u32)*p << 24; return 0; }
// as ._Z1fPKhPj 00a402dc
