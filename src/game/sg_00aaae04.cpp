#include "wkc2.h"
struct Dv_00aaae04 { char z[304]; void* m; char y[8]; }; struct Rc_00aaae04 { int id; Dv_00aaae04* m_4; u32 m_8; int m_12; }; struct Gr_00aaae04 { u32 a; Rc_00aaae04* m_4; int m_8, m_12; }; extern Gr_00aaae04 g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5fa8();
static inline Rc_00aaae04* fi() { int t = fn_00aacba8(); Rc_00aaae04* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaae04* dv() { Rc_00aaae04* r = fi(); return &r->m_4[r->m_12]; }
void* f_00aaae04(void* x) { Dv_00aaae04* d = dv(); void* o = d->m; if (x == 0) x = (void*)fn_00ab5fa8; d->m = x; return o; }
// as ._Z10f_00aaae04Pv 00aaae04
