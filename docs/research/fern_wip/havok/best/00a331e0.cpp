#include "wkc2.h"
struct Pp { int a, b; }; typedef u64 __attribute__((may_alias)) ua; static inline u64 F2(const Pp& p) { return *(const u64*)&p; }
static inline u64 F5(const Pp& p) { return *(const ua*)&p; }
static inline u64 F6(const Pp& p) { return *(const volatile u64*)&p; }
static inline u64 F7(const Pp& p) { u64 v; __asm__("" : "=r"(v) : "0"(*(const u64*)&p)); return v; }
struct Pr { u32 a, b; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; Gs g_01531688_ = {1};
extern "C" { int fn_00a3ce2c(u64); int fn_00a3ce74(u64, u64); void fn_00a43fc8(Pr*, Pr*); }
static inline int in(E32* e, Pp& k, u32 id) { if (fn_00a3ce74(e->m_4.b | ((u64)e->m_4.a << 32), *(volatile u64*)&k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return 1; } return 0; }
void f(Pp k, u32 id) { if (fn_00a3ce2c(F2(k))) return; u32 p = (u32)g_01531688_.m_1932; for (int i = 0; i < 256; i++, p += 32) { E32* e = (E32*)p; if (fn_00a3ce74(e->m_4.b | ((u64)e->m_4.a << 32), *(volatile u64*)&k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; } } }
// as ._Z1f2Ppj 00a331e0
