#include "wkc2.h"
struct E8 { u16 a, b, c, d; };
extern "C" { u32 fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); void fn_00bc8580(void*, const void*, u32); }
struct Vt { u32 m_0, m_4; E8* m_8; void g(u32 n) { if (m_0 > n) return; E8* q = (E8*)fn_00b2e4dc(n * 8, 16); E8* o = m_8; fn_00bc8580(q, o, m_4 * 8); if (m_8) fn_00b2e380(m_8, m_0 * 8); m_8 = q; m_0 = n; } void p(u16 a, u16 b, u16 c, u16 d) { if (m_4 < m_0) { E8* q = m_8 + m_4; if (q) { q->d = d; q->c = c; q->b = b; q->a = a; } m_4++; } else { g(m_4 + 4); if (m_4 < m_0) { E8* q = m_8 + m_4; if (q) { q->d = d; q->c = c; q->b = b; q->a = a; } m_4++; } } } };
struct Ow { char z[12]; Vt m_12; };
void f(Ow* p, u16 a, u16 b, u16 c, u16 d) { p->m_12.p(a, b, c, d); }
// as ._Z1fP2Owtttt 00b0bc8c
