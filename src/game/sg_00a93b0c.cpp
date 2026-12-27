#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Rs_00a93b0c { char z[12]; int m_12; char y[124]; int m_140, m_144; char* m_148; char m_152[256]; int m_408; char w[12]; }; struct Gr_00a93b0c { int a; Rs_00a93b0c* m_4; int m_8; }; extern Gr_00a93b0c g_01538a80_; extern "C" { void fn_00a8047c(void*, void*, int); void fn_00aa5524(float); }
Rs_00a93b0c* f_00a93b0c(int id, const char* n) { if (id >= 0 && id <= g_01538a80_.m_8 - 1) { Rs_00a93b0c* s = &g_01538a80_.m_4[id]; if (s->m_12 & 1) return s; } if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxres.c", 166, "sgxRes%s unknown ID (%d)\n", n, id); return 0; }
// as ._Z10f_00a93b0ciPKc 00a93b0c
