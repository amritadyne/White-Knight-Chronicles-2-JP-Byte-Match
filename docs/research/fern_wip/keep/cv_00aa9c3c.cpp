#include "wkc2.h"
struct Ct { int m_0; int a, b; int m_12; }; struct Gc { int z; Ct* m_4; int m_8, m_12; }; extern Gc g_0153abd0_; extern int g_0141c3d0_[], x_; extern void *g_014324a8_[], *g_014324b0_[]; extern "C" { int fn_00aacba8(); void fn_00ab5c10(void*, const char*, int, const char*, ...); }
static inline Ct* fc() { int id = fn_00aacba8(); Ct* v = g_0153abd0_.m_4; for (int i = 0; i < g_0153abd0_.m_8; i++) { if (v[i].m_0 == id) return &v[i]; } return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }
static inline u32 g() { Ct* c = fc(); int r; if (c->m_12 <= 0) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 269, "'%sPopContext' context stack underflow\n", g_014324b0_[0]); r = 0; } else { c->m_12--; r = 1; } return r; }
int f() { return g(); }
// as ._Z1fv 00aa9c3c
