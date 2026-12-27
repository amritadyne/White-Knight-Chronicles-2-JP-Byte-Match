#include "wkc2.h"
void f(const u8* p, u32* o, u32 n) { const u8* zz0_ = p; while (n >= 4) { *o = p[0] | (zz0_[1] << 8) | (p[2] << 16) | (p[3] << 24); p += 4; o++; n -= 4; } }
// as ._Z1fPKhPjj 00a40384
