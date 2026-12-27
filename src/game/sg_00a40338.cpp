#include "wkc2.h"
void f_00a40338(const u32* p, u8* o, u32 n) { while (n >= 4) { u32 v = *p++; o[0] = v; o[1] = v >> 8; o[2] = v >> 16; o[3] = v >> 24; o += 4; n -= 4; } }
// as ._Z10f_00a40338PKjPhj 00a40338
