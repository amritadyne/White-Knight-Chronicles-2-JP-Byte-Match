// flags: -O2
#include "wkc2.h"
union B8 { u64 v; struct { u32 x, y; }; u8 b[8]; }; struct Dx { char z[64]; B8 m_64; };
struct Cb { u32 m_0, m_4; u32* p; void w(u32 a, u32 b) { p[0] = a; p[1] = b; p += 2; } };
static inline void cv(void* a, const void* b) { u8* q = (u8*)a; const u8* v = (const u8*)b; q[0] = v[0]; q[2] = v[2]; q[1] = v[1]; q[3] = v[3]; q[4] = v[4]; q[5] = v[5]; q[6] = v[6]; q[7] = v[7]; }
void f(Dx* d, Cb* c, B8* v) { B8 u; cv(&u, v); if (d->m_64.v == u.v) return; d->m_64.v = u.v; u32 x = v->x, y = v->y; c->w(0x4031c, x); c->w(0x4037c, y); }
// as ._Z1fP2DxP2CbP2B8 00b45d0c
