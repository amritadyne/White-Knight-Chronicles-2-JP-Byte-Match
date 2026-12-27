#include "wkc2.h"
struct Dv_00aab7ac { char z[276]; int m; char y[36]; }; struct Rc_00aab7ac { int id; Dv_00aab7ac* m_4; u32 m_8; int m_12; }; struct Gr_00aab7ac { u32 a; Rc_00aab7ac* m_4; int m_8, m_12; }; extern Gr_00aab7ac g_0153abd0_; extern "C" int fn_00aacba8(); 
static inline Rc_00aab7ac* fi() { int t = fn_00aacba8(); Rc_00aab7ac* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aab7ac* dv() { Rc_00aab7ac* r = fi(); return &r->m_4[r->m_12]; }
int f_00aab7ac() { return dv()->m; }
// as ._Z10f_00aab7acv 00aab7ac
