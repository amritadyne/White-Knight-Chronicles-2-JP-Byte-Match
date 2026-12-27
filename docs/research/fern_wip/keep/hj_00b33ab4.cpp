#include "wkc2.h"
struct Es { u32 m_0; int m_4; u8 m_8; };
struct Bq { u32 m_0; u32 m_4; Es* m_8; u32 m_12; u8 m_16; u32 m_20; };
struct Mu { char z[24]; }; struct Cv { char z[8]; };
struct Fq : Bq { u32 m_24, m_28; Mu m_32, m_56; Cv m_80, m_88; int m_96; u32 m_100; };
extern "C" { int fn_0105af08(Mu*, u64); int fn_0105af28(Mu*); int fn_0105af48(Cv*); int fn_0105b1c8(Mu*); void fn_00b2e380(u32, u32); u32 fn_00b2e4dc(u32, u32); void fn_00bcc1d0(const char*, ...); }
static inline void rd(Es* e, u32* o, u8* k) { u32 t = e->m_0; *k = e->m_8; e->m_8 = 0; *o = t; }
u32 f(Fq* q, u32* z, u8* k, u32* ix) { fn_0105af08(&q->m_32, 0); u32 r = 0; *z = 0; u32 n = (q->m_24 + 1) % q->m_0; if (n != q->m_28) { Es* e = &q->m_8[n]; *ix = n; *z = q->m_12; rd(e, &r, k); } fn_0105af28(&q->m_32); return r; }
// as ._Z1fP2FqPjPhS1_ 00b33ab4
