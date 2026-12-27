#include "wkc2.h"
struct Dv_00aaa828 { char z[264]; void* m; char y[48]; }; struct Rc_00aaa828 { int id; Dv_00aaa828* m_4; u32 m_8; int m_12; }; struct Gr_00aaa828 { u32 a; Rc_00aaa828* m_4; int m_8, m_12; }; extern Gr_00aaa828 g_0153abd0_; extern "C" int fn_00aacba8(); 
static inline Rc_00aaa828* fi() { int t = fn_00aacba8(); Rc_00aaa828* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaa828* dv() { Rc_00aaa828* r = fi(); return &r->m_4[r->m_12]; }
void* f_00aaa828() { return dv()->m; }
// as ._Z10f_00aaa828v 00aaa828
