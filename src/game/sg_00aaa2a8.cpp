#include "wkc2.h"
struct Dv_00aaa2a8 { char z[272]; int m_272; char y[36]; void* m_312; }; struct Rc_00aaa2a8 { int id; Dv_00aaa2a8* m_4; u32 m_8; int m_12; }; struct Gr_00aaa2a8 { u32 a; Rc_00aaa2a8* m_4; int m_8, m_12; }; extern Gr_00aaa2a8 g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5f84();static inline Rc_00aaa2a8* fi() { int t = fn_00aacba8(); Rc_00aaa2a8* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaa2a8* dv() { Rc_00aaa2a8* r = fi(); return &r->m_4[r->m_12]; }
void* f_00aaa2a8(void* x) { Dv_00aaa2a8* d = dv(); void* o = d->m_312; if (x == 0) x = (void*)fn_00ab5f84; d->m_312 = x; return o; }
// as ._Z10f_00aaa2a8Pv 00aaa2a8
