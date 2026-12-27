#include "wkc2.h"
struct Cx { u32 *a, *b, *m_8; };
struct S8 { union { u32 m_0; struct { u16 a, b; }; u8 c[4]; }; }; struct Rs { char z[48]; u16 x; u16 m_50; u32 m_52, m_56; }; extern const u16 g_011be370_[]; struct Hf { u16 v[15]; u16 w[1]; };
void f(void* p, Cx* c, u32 a, u32 b, u32 d, u32 e, u32 f) { u32* q = c->m_8; q[0] = a * 32 + 0x41a0c; q[1] = ((e << 7) & 0x7fff80) | (d << 19) | ((f & 0xffff) << 4) | (b << 31); c->m_8 = q + 2; }
// as ._Z1fPvP2Cxjjjjj 00b45f44
