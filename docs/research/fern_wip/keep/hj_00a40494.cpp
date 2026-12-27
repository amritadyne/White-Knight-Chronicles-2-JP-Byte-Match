#include "wkc2.h"
int f(u8* p, int v) { int r = 2; if (p) { *p++ = v >> 24; *p++ = v >> 16; *p++ = v >> 8; *p = v; r = 0; } return r & 2; }
// as ._Z1fPhi 00a40494
