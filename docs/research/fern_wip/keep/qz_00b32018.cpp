#include "wkc2.h"
extern "C" { void fn_00bcdc40(void*) throw(); u64 fn_00bcdc60(u64) throw(); }
struct Hp; struct Bk { void* operator new(__SIZE_TYPE__, void* p) { return p; } void operator delete(void* p) { fn_00bcdc40(p); } u32 m_0, m_4; union { u32 m_8w; struct { u16 m_8, m_10; }; }; u32 m_12, m_16, m_20, m_24, m_28, m_32; Bk* m_36; Bk* m_40; Hp* m_44; Bk() : m_0(0), m_4(0), m_8w(0), m_12(0), m_16(0), m_20(0), m_24(0), m_28(0), m_32(0), m_36(0), m_40(0), m_44(0) {} };
extern "C" { u64 fn_00bcdc60(u64) throw(); void fn_00bcdc40(void*) throw(); }
struct Hp { u32 m_0, m_4, m_8, m_12, m_16, m_20; Bk* m_24; Bk* m_28; Bk* al(u32 n, u32 a); };
Bk* Hp::al(u32 n, u32 a) { if (!m_24) return 0; u64 r = fn_00bcdc60(48); if (!r) return 0; Bk* b = new ((void*)r) Bk; if (n & 15) n = (n & ~15) + 16; for (Bk* p = m_28; p; p = p->m_36) { u32 e = p->m_28; u32 r = e % a; if (r) e += a - r; if (e <= p->m_32 && p->m_0 != e && p->m_32 - e >= n) { b->m_28 = e + n; b->m_8 = a; b->m_32 = p->m_32; b->m_0 = e; Bk* q = p->m_36; p->m_32 = e; b->m_36 = q; if (q) q->m_40 = b; p->m_36 = b; b->m_40 = p; b->m_4 = b->m_0 - m_8 + m_4; b->m_10 = m_0; b->m_44 = this; b->m_12 = n; m_16++; m_20 += n; return b; } } delete b; return 0; }
// as ._ZN2Hp2alEjj 00b32018
