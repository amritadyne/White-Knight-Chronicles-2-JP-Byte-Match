#include "wkc2.h"
extern "C" { extern int g_0141c3d0_[]; extern void* g_014324a8_[]; void fn_00ab5c10(void*, const char*, int, const char*, ...); }
struct Rq { int z; s64* m_4; s64* m_8; int y[2]; char* m_20; s64 m_24; int m_32; }; extern "C" { void fn_00aacdf8(const char*, Rq*); }
extern "C" { int fn_01058a08(int); int fn_01058908(int); }
static void __attribute__((noinline)) stub_00aac7c8() { __asm__ volatile ("" : : : "memory"); }
int f(int* m, int j, Rq* q) { if (g_0141c3d0_[0] & 8) fn_00aacdf8("Disc close", q); s64* h = q->m_4; int w = *m; int k = *h; if (k >= 0) { if (w == 2 || w == 5 || w == 7) { stub_00aac7c8(); int r = fn_01058a08(k); if (r) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileps3.c", 1091, "failed to sync file (%X)\n", r); } } { stub_00aac7c8(); int r = fn_01058908(k); if (r) { if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileps3.c", 1101, "failed to close file (%X)\n", r); } } } *q->m_4 = -1; *q->m_8 = 0; return 0; }
// as ._Z1fPiiP2Rq 00aadf80
