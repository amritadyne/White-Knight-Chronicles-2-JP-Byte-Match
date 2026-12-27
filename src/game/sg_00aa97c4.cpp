#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; extern const char* g_014324b0_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Ct_00aa97c4 { int m_0, m_4, m_8, m_12; }; struct Gc_00aa97c4 { int m_0; Ct_00aa97c4* m_4; int m_8; int m_12; }; extern "C" { extern Gc_00aa97c4 g_0153abd0_; }
Ct_00aa97c4* f_00aa97c4(int k, const char* n) { if (k < 0 || k > g_0153abd0_.m_8 - 1) { if (n) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 165, "'%s%s' unknown context ID (%d)\n", g_014324b0_[0], n, k); } return 0; } return &g_0153abd0_.m_4[k]; }
// as ._Z10f_00aa97c4iPKc 00aa97c4
