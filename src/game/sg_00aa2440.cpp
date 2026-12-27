#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sn_00aa2440 { char z[60]; char m_60[304]; s8 m_364[16]; }; extern "C" { static Sn_00aa2440* __attribute__((noinline)) stub_00a9c84c(int, const char*) { Sn_00aa2440* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00aa6e64(void*, int, int); }
static inline bool ck(int i) { if ((u32)i > 3) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1996, "out of filter index (%d)", i); return 0; } return 1; }
void f_00aa2440(int id, int i, float v) { Sn_00aa2440* s = stub_00a9c84c(id, "SetFilterGain"); if (!s) return; if (!ck(i)) return; int q = 16384; if (v < 4.0f) { q = 0; if (!(v < 0.0f)) q = (int)(v * 4096.0f); } fn_00aa6e64(s->m_60, i + 34, q); }
// as ._Z10f_00aa2440iif 00aa2440
