#include "wkc2.h"
struct Cb_00b45f44 { int x[2]; u32* p;  };
void f_00b45f44(void*, Cb_00b45f44* c, s8 i, s8 e, s8 mn, s8 mx, s8 a) { u32* p = c->p; p[0] = (((i & 255) * 32 + 6668) | 0x40000); u32 v = ((255 & a) << 4) | (((mx << 7) & 0x7fff80) | (mn << 19)); v = v | (e << 31); p[1] = v; c->p = 2 + p; }
// as ._Z10f_00b45f44PvP11Cb_00b45f44aaaaa 00b45f44
