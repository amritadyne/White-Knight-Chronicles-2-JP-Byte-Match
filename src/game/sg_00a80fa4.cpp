#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Vt_00a80fa4 { void* z[8]; char* (*m_32)(int); void* m_36; }; struct Fs_00a80fa4 { int z[4]; u8 m_16, m_17; int m_20; int m_24; Vt_00a80fa4* m_28; }; struct Gd_00a80fa4 { char z[60]; Fs_00a80fa4* m_60; int m_64; }; extern "C" { extern Gd_00a80fa4 g_01534b84_; }
typedef char* (*FN)(int);
static inline Fs_00a80fa4* fs(int h, const char* n) { if (h < 0 || h > g_01534b84_.m_64 - 1 || !g_01534b84_.m_60[h].m_16) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxfilestr.c", 201, "'sgxFileStr%s' unknown file stream ID (%d)\n", n, h); return 0; } return &g_01534b84_.m_60[h]; }
char* f_00a80fa4(int h) { Fs_00a80fa4* s = fs(h, "GetData"); if (s) { if (s->m_28->m_32) return s->m_28->m_32(s->m_20); } return 0; }
// as ._Z10f_00a80fa4i 00a80fa4
