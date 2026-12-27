#include "wkc2.h"
struct Dv_00aaa484 { char z[308]; void* m; char y[4]; }; struct Rc_00aaa484 { int id; Dv_00aaa484* m_4; u32 m_8; int m_12; }; struct Gr_00aaa484 { u32 a; Rc_00aaa484* m_4; int m_8, m_12; }; extern Gr_00aaa484 g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5fa8();
static inline Rc_00aaa484* fi() { int t = fn_00aacba8(); Rc_00aaa484* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaa484* dv() { Rc_00aaa484* r = fi(); return &r->m_4[r->m_12]; }
void* f_00aaa484(void* x) { Dv_00aaa484* d = dv(); void* o = d->m; if (x == 0) x = (void*)fn_00ab5fa8; d->m = x; return o; }
// as ._Z10f_00aaa484Pv 00aaa484
