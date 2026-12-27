#include "wkc2.h"
typedef u32 __attribute__((may_alias)) ua; // read and written through a union in the original
struct Qi { u32 a, b, c, d; };
struct Bk { u32 m_0; u32 m_4; s16 m_8, m_10; u32 m_12; u32 m_16; ua m_20, m_24, m_28, m_32; Bk* volatile m_36; Bk* m_40; };
struct Hp { u32 m_0, m_4, m_8, m_12, m_16, m_20; Bk* volatile m_24; };
u32 f(Hp* h, Qi* o, u32 k, u32 mx) { if (!o || !k || !h->m_24) return 0; u32 n = 0, t = 0; for (Bk* p = h->m_24; p != 0; p = p->m_36) { if (p->m_36 == 0) break; if (n >= k) break; if (mx != 0 && mx <= t) break; Bk* b = p->m_36; u32 e = p->m_28; u32 r = e % b->m_8; if (r) e += b->m_8 - r; if (e < p->m_32 && e != b->m_0) { o->a = b->m_0; u32 d = b->m_0 - e; b->m_28 -= d; b->m_0 = e; o->b = b->m_4; o->c = b->m_12; b->m_4 = e - h->m_4 + h->m_8; o->d = e - o->a; t += d; o++; n++; p->m_32 = e;  } } return n; }
// as ._Z1fP2HpP2Qijj 00b31d7c
