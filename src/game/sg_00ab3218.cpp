#include "wkc2.h"
struct Fh_00ab3218 { u32 m_0; u8 m_4, m_5, m_6, m_7; u32 z[3]; int m_20, m_24, m_28; char y[648]; }; struct Gf_00ab3218 { u32 a; Fh_00ab3218* m_4; int m_8; }; extern Gf_00ab3218 g_0153d1d0_; extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern const char* const g_014324b0_[]; extern "C" int fn_00ab5c10(u32, const char*, int, const char*, ...);
static inline Fh_00ab3218* fh(int h, const char* n) { if (h >= 0 && h <= g_0153d1d0_.m_8 - 1) { Fh_00ab3218* s = &g_0153d1d0_.m_4[h]; if (s->m_4 != 0 && s->m_7 != 1) return s; } if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileslot.c", 237, "'%s%s' unknown file handle ID (%d)\n", g_014324b0_[0], n, h); return 0; }
int f_00ab3218(int h) { Fh_00ab3218* s = fh(h, "GetOpenQueue"); if (s) return s->m_20; return -1; }
// as ._Z10f_00ab3218i 00ab3218
