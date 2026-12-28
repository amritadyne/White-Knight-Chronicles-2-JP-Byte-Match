#include "wkc2.h"
static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }
struct Ck { u32 m_0, m_4; }; struct Wq { u32 a, b, m_8; };
char* f(Wq* p, u32 id, u32* n) { Wq p_r = *p; u32 i = 16; __typeof__(p_r.m_8) b153 = p_r.m_8; while ((int)le(b153) > (int)i) { Ck* c = (Ck*)((char*)p + i); i += 8; if (le(c->m_0) == id) { if (n) *n = le(c->m_4); return (char*)p + i; } i += le(c->m_4); } if (n) *n = 0; return 0; }
// as ._Z1fP2WqjPj 00a93654
