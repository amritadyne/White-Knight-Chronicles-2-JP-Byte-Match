#include "wkc2.h"
struct Dv_00aaa984 { u32 a[2]; char m_8[308]; }; struct Rc_00aaa984 { int id; Dv_00aaa984* m_4; u32 m_8; int m_12; }; struct Gr_00aaa984 { u32 a; Rc_00aaa984* m_4; int m_8, m_12; }; extern Gr_00aaa984 g_0153abd0_; extern "C" int fn_00aacba8();
static inline Rc_00aaa984* fi() { int t = fn_00aacba8(); Rc_00aaa984* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline Dv_00aaa984* dv() { Rc_00aaa984* r = fi(); return &r->m_4[r->m_12]; }
char* f_00aaa984() { return dv()->m_8; }
// as ._Z10f_00aaa984v 00aaa984
