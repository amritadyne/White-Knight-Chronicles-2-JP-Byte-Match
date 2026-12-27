#include "wkc2.h"
struct Dv_00aaaf90 { char z[300]; void* m; char y[12]; }; struct Rc_00aaaf90 { int id; Dv_00aaaf90* m_4; u32 m_8; int m_12; }; struct Gr_00aaaf90 { u32 a; Rc_00aaaf90* m_4; int m_8, m_12; }; extern Gr_00aaaf90 g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab679c();
static inline Rc_00aaaf90* fi() { int t = fn_00aacba8(); Rc_00aaaf90* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaaf90* dv() { Rc_00aaaf90* r = fi(); return &r->m_4[r->m_12]; }
void* f_00aaaf90(void* x) { Dv_00aaaf90* d = dv(); void* o = d->m; if (x == 0) x = (void*)fn_00ab679c; d->m = x; return o; }
// as ._Z10f_00aaaf90Pv 00aaaf90
