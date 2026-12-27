#include "wkc2.h"
u32 f(u8* p, u32 v) { if (!p) return 2; *p++ = v >> 24; *p++ = v >> 16; *p++ = v >> 8; *p = v; return 0; }
// as ._Z1fPhj 00a40528
