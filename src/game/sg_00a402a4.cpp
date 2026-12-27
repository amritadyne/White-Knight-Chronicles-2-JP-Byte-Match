#include "wkc2.h"
u32 f_00a402a4(u8* p, u32 v) { int r = 2; if (p) { *p++ = v; *p++ = v >> 8; *p++ = v >> 16; *p = v >> 24; r = 0; } return r & 2; }
// as ._Z10f_00a402a4Phj 00a402a4
