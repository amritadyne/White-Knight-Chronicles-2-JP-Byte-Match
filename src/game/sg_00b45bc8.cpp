#include "wkc2.h"
struct Cx_00b45bc8 { u32 *a, *b, *m_8; };
struct S8_00b45bc8 { union { u32 m_0; struct { u16 a, b; }; u8 c[4]; }; }; struct Rs_00b45bc8 { char z[48]; u16 x; u16 m_50; u32 m_52, m_56; }; extern const u16 g_011be370_[]; struct Hf_00b45bc8 { u16 v[15]; u16 w[1]; };
void f_00b45bc8(Rs_00b45bc8* p, Cx_00b45bc8* c, S8_00b45bc8* s) { if (p->m_56 == s->m_0) return; p->m_56 = s->m_0; u16 a = g_011be370_[s->c[0]], b = g_011be370_[s->c[1]], d = g_011be370_[s->c[2]], e = g_011be370_[s->c[3]]; u32* q = c->m_8; q[0] = 0x80314; q[1] = a | (d << 16); q[2] = b | (e << 16); c->m_8 = q + 3; }
// as ._Z10f_00b45bc8P11Rs_00b45bc8P11Cx_00b45bc8P11S8_00b45bc8 00b45bc8
