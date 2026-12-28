// flags: -O2
#include "wkc2.h"
struct Dv_00aab074 { char z[296]; void* m; char y[16]; }; struct Rc_00aab074 { int id; Dv_00aab074* m_4; u32 m_8; int m_12; }; struct Gr_00aab074 { u32 a; Rc_00aab074* m_4; int m_8, m_12; }; extern Gr_00aab074 g_0153abd0_; extern "C" int fn_00aacba8(); 
static inline int id(int i) { return g_0153abd0_.m_4[i].id; } static inline Rc_00aab074* fi() { int t = fn_00aacba8(); Rc_00aab074* r = 0; for (int i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) { r = &g_0153abd0_.m_4[i]; break; } if (r) return r; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern u32 g_014324b0_[]; extern "C" int fn_00ab5c10(u32, const char*, int, const char*, ...);
int f_00aa9c3c() { Rc_00aab074* r = fi(); if (r->m_12 > 0) { r->m_12--; return 1; } if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 269, "'%sPopContext' context stack underflow\n", g_014324b0_[0]); return 0; }
