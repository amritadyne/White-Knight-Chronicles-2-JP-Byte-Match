#include "wkc2.h"
struct Dv_00aa9f34 { int m_0, m_4; char z[264]; int m_272, m_276; char y[32]; void* m_312; }; struct Rc_00aa9f34 { int id; Dv_00aa9f34* m_4; u32 m_8; int m_12; }; struct Gr_00aa9f34 { u32 a; Rc_00aa9f34* m_4; int m_8, m_12; }; extern Gr_00aa9f34 g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5f84();static inline Rc_00aa9f34* fi() { int t = fn_00aacba8(); Rc_00aa9f34* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aa9f34* dv() { Rc_00aa9f34* r = fi(); return &r->m_4[r->m_12]; }
extern "C" int fn_00ab0f9c(int, const char*);
extern "C" int  fn_00aaba8c(int, const char*);
void f_00aa9f34(int v) { Dv_00aa9f34* d = dv(); int k = fn_00aaba8c(v, "SetCurDevice"); if (k >= 0) d->m_4 = k; }
// as ._Z10f_00aa9f34i 00aa9f34
