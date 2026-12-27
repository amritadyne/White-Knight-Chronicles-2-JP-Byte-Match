#include "wkc2.h"
struct Pr { u32 a, b; }; struct K8 { u64 v; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; Gs g_01531688_ = {1};
extern "C" { int fn_00a3ce2c(K8); int fn_00a3ce74(u64, K8); void fn_00a43fc8(Pr*, Pr*); }
void f(K8 k, u32 id) { if (fn_00a3ce2c(k)) return; for (int i = 0; i < 256; i++) { E32* e = &g_01531688_.m_1932[i]; if (fn_00a3ce74(((u64)e->m_4.a << 32) | e->m_4.b, k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; } } }
// as ._Z1f2K8j 00a331e0
