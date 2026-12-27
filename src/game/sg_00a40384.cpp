#include "wkc2.h"
static inline u32 b4(const u8* p) { return p[0] | (p[1] << 8) | (p[2] << 16) | (p[3] << 24); }
void f_00a40384(const u8* p, u32* o, u32 n) { while (n >= 4) { u32 v = *p++; v |= *p++ << 8; v |= *p++ << 16; v |= *p++ << 24; *o++ = v; n -= 4; } }
// as ._Z10f_00a40384PKhPjj 00a40384
