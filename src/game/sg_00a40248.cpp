#include "wkc2.h"
u32 f_00a40248(const u8* p, u32* o) { u32 r = 2; if (__builtin_expect(p != 0, 1) && o) { *o = *p++; *o |= (u32)*p++ << 8; *o |= (u32)*p++ << 16; *o |= (u32)*p << 24; r = 0; } return r & 2; }
// as ._Z10f_00a40248PKhPj 00a40248
