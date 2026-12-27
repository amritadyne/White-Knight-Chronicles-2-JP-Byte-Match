#include "wkc2.h"
struct Cu { u32 z[2]; u32* m_8; }; struct Hd { u32 z[2]; u32 m_8; };
struct R4 { u16 x, y, w, h; };
static inline void cv(Cu* c, u16 x, u16 y, u16 w, u16 h) { u32* p = c->m_8; p[0] = 0x808c0; p[1] = x | (w << 16); p[2] = y | (h << 16); c->m_8 = p + 3; }
struct Sb { char z[2676]; u8 m_2676; char y[11]; R4 m_2688; void sv(Cu* c, u16 x, u16 y, u16 w, u16 h) { cv(c, x, y, w, h); m_2676 = 1; m_2688.x = x; m_2688.y = y; m_2688.w = w; m_2688.h = h; } }; struct Dv { char z[68]; R4 m_68; char y[644]; Sb s; };
void f(Dv* d, Hd* q, u16 x, u16 y, u16 w, u16 h) { Cu* c = (Cu*)(q->m_8 + 8); d->s.sv(c, x, y, w, h); d->m_68.x = x; d->m_68.y = y; d->m_68.w = w; d->m_68.h = h; }
// as ._Z1fP2DvP2Hdtttt 00b40ca8
