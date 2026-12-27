#include "wkc2.h"
struct Dv_00aab074 { char z[296]; void* m; char y[16]; }; struct Rc_00aab074 { int id; Dv_00aab074* m_4; u32 m_8; int m_12; }; struct Gr_00aab074 { u32 a; Rc_00aab074* m_4; int m_8, m_12; }; extern Gr_00aab074 g_0153abd0_; extern "C" int fn_00aacba8(); 
static inline Rc_00aab074* fi() { int t = fn_00aacba8(); Rc_00aab074* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aab074* dv() { Rc_00aab074* r = fi(); return &r->m_4[r->m_12]; }
void* f_00aab074() { return dv()->m; }
// as ._Z10f_00aab074v 00aab074
