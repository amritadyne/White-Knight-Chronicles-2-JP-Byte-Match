#include "wkc2.h"
struct Cb { u32 m_0, m_4; u32* p; };
void f(void* d, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a) { u32* q = c->p; q[0] = (((i << 5) & 0x1fe0) + 6668) | 0x40000; q[1] = (e << 31) | ((((mx << 7) & 0x7fff80) | (mn << 19)) | ((a << 4) & 0xff0)); c->p = q + 2; }
// as ._Z1fPvP2Cbjjjjj 00b45f44
