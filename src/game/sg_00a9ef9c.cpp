#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sn_00a9ef9c { char z[60]; char m_60[304]; s8 m_364[16]; } ; extern "C" { static Sn_00a9ef9c* __attribute__((noinline)) stub_00a9c84c(int, const char*) { Sn_00a9ef9c* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00aa6dcc(void*, int); }
void f_00a9ef9c(int id, int c, int v) { Sn_00a9ef9c* s = stub_00a9c84c(id, "SetChannelVolume"); if (!s) return; if ((u32)c > 15) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 2639, "out of range channel (%d)\n", c); return; } int q = 0; if (v > -1) { q = v; if (v > 128) q = 128; } s->m_364[c] = q; fn_00aa6dcc(s->m_60, 8); }
// as ._Z10f_00a9ef9ciii 00a9ef9c
