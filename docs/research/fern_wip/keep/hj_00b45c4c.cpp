#include "wkc2.h"
struct Cx { u32 *a, *b, *m_8; };
struct S8 { union { u32 m_0; struct { u16 a, b; }; u8 c[4]; }; }; struct Rs { char z[48]; u16 x; u16 m_50; u32 m_52, m_56; }; struct Hf { u16 v[15]; u16 w[1]; }; extern const Hf g_011be370_;
void f(Rs* p, Cx* c, S8* s) { if (p->m_50 == s->a) return; p->m_50 = s->a; u16 a = g_011be370_.w[s->c[0]], b = g_011be370_.w[s->c[1]]; u32* q = c->m_8; q[0] = 0x40320; q[1] = a | (b << 16); c->m_8 = q + 2; }
// as ._Z1fP2RsP2CxP2S8 00b45c4c
