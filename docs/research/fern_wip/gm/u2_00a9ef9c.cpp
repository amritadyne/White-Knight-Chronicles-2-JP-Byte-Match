#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sn { char z[60]; char m_60[304]; s8 m_364[16]; } ; extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6dcc(void*, int); }
void f(int id, int c, int v) { Sn* s = fn_00a9c84c(id, "SetChannelVolume"); if (!s) return; if ((u32)c > 15) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 2639, "out of range channel (%d)\n", c); return; } int q = 0; if (v > -1) { q = v; if (v > 128) q = 128; } s->m_364[c] = q; fn_00aa6dcc(s->m_60, 8); }
// as ._Z1fiii 00a9ef9c
