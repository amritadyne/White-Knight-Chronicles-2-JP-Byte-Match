extern "C" void stub_any();
#include "wkc2.h"
u32 f(const u8* s) { if (!s) return 0xffffffff; u32 c = 0xffffffff; for (; *s; s++) { u32 v = (u8)(c ^ *s); for (int i = 0; i < 8; i++) { if (v & 1) v = (v >> 1) ^ 0xedb88320; else v >>= 1; } c = v ^ (c >> 8); } return c; }
// as ._Z1fPKh 00b63da8
