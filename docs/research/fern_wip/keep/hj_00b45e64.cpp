#include "wkc2.h"
struct Cv { s8 r, g, b, a; }; struct Ex { u32 m_0, m_4, m_8, m_12; }; struct Dx { char z[336]; Ex e[8]; };
struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } };
void f(Dx* d, Cb* c, u32 n, Cv* v) { Ex* e = (Ex*)((char*)((Ex*)d + n) + 336); if (e->m_8 == *(u32*)v) return; e->m_8 = *(u32*)v; c->w((((n * 32) & 0x1fe0) + 6664) | 0x40000, (v->r & 255) | ((v->b << 16) & 0xff0000) | ((v->g << 8) & 0xff00) | ((v->a << 12) & 0xff000)); }
// as ._Z1fP2DxP2CbjP2Cv 00b45e64
