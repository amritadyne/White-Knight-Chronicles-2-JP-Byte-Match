#include "wkc2.h"
struct Dv_00aa9e88 { int m_0, m_4; char z[264]; int m_272, m_276; char y[32]; void* m_312; }; struct Rc_00aa9e88 { int id; Dv_00aa9e88* m_4; u32 m_8; int m_12; }; struct Gr_00aa9e88 { u32 a; Rc_00aa9e88* m_4; int m_8, m_12; }; extern Gr_00aa9e88 g_0153abd0_; extern "C" int fn_00aacba8(); extern "C" void fn_00ab5f84();static inline Rc_00aa9e88* fi() { int t = fn_00aacba8(); Rc_00aa9e88* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aa9e88* dv() { Rc_00aa9e88* r = fi(); return &r->m_4[r->m_12]; }
int f_00aa9e88() { return dv()->m_4; }
// as ._Z10f_00aa9e88v 00aa9e88
