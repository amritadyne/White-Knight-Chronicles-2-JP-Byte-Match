#include "wkc2.h"
struct Cb { int x[2]; u32* p;  };
void f(void*, Cb* c, s8 i, s8 e, s8 mn, s8 mx, s8 a) { u32* p = c->p; p[0] = (((i & 255) * 32 + 6668) | 0x40000); u32 v = (((mx << 7) & 0x7fff80) | (mn << 19)) | ((255 & a) << 4); v = v | (e << 31); p[1] = v; c->p = 2 + p; }
// as ._Z1fPvP2Cbjjjjj 00b45f44
