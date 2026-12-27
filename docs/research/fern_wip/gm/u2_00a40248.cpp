#include "wkc2.h"
u32 f(const u8* p, u32* o) { u32 r = 2; if (__builtin_expect(p != 0, 1) && o) { *o = *p++; *o |= (u32)*p++ << 8; *o |= (u32)*p++ << 16; *o |= (u32)*p << 24; r = 0; } return r & 2; }
// as ._Z1fPKhPj 00a40248
