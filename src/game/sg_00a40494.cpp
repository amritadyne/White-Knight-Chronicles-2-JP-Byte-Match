#include "wkc2.h"
u32 f_00a40494(u8* p, int v) { int r = 2; if (p) { *p++ = v >> 24; *p++ = v >> 16; *p++ = v >> 8; *p = v; r = 0; } return r & 2; }
// as ._Z10f_00a40494Phi 00a40494
