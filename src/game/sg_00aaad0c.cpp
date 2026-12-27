#include "wkc2.h"
struct Dv_00aaad0c { char z[304]; void* m; char y[8]; }; struct Rc_00aaad0c { int id; Dv_00aaad0c* m_4; u32 m_8; int m_12; }; struct Gr_00aaad0c { u32 a; Rc_00aaad0c* m_4; int m_8, m_12; }; extern Gr_00aaad0c g_0153abd0_; extern "C" int fn_00aacba8(); 
static inline Rc_00aaad0c* fi() { int t = fn_00aacba8(); Rc_00aaad0c* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaad0c* dv() { Rc_00aaad0c* r = fi(); return &r->m_4[r->m_12]; }
void* f_00aaad0c() { return dv()->m; }
// as ._Z10f_00aaad0cv 00aaad0c
