#include "wkc2.h"
struct Dv_00aaa614 { char z[272]; int m_272; char y[36]; void* m_312; }; struct Rc_00aaa614 { int id; Dv_00aaa614* m_4; u32 m_8; int m_12; }; struct Gr_00aaa614 { u32 a; Rc_00aaa614* m_4; int m_8, m_12; }; extern Gr_00aaa614 g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5f84();static inline Rc_00aaa614* fi() { int t = fn_00aacba8(); Rc_00aaa614* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaa614* dv() { Rc_00aaa614* r = fi(); return &r->m_4[r->m_12]; }
void f_00aaa614(int x) { dv()->m_272 = x; }
// as ._Z10f_00aaa614i 00aaa614
