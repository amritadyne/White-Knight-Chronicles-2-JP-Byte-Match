// flags: -O2
#include "wkc2.h"
struct Pc { u32 z[2]; u32* m_8; }; struct Cb { u32 m_0, m_4; Pc* m_8; }; struct Sx { char z[2676]; u8 m_2676; char q[11]; u16 x, y, w, h; }; struct Dx { char z[68]; u16 x, y, w, h; char q[644]; Sx s; };
void f(Dx* d, Cb* c, u16 x, u16 y, u16 w, u16 h) { Pc* q = (Pc*)((char*)c->m_8 + 8); Sx* sx = &d->s; u32* p = q->m_8; q->m_8 = p + 3; p[1] = w << 16 | x; p[0] = 0x808c0; p[2] = h << 16 | y; sx->m_2676 = 1; sx->x = x; sx->y = y; sx->w = w; sx->h = h; d->x = x; d->y = y; d->w = w; d->h = h; }
// as ._Z1fP2DxP2Cbtttt 00b40ca8
