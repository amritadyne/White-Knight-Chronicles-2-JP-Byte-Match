#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
struct Sn_00a9f080 { char z[60]; char m_60[508]; s8 m_568[4]; } __attribute__((aligned(16))); extern "C" { static Sn_00a9f080* __attribute__((noinline)) stub_00a9c84c(int, const char*) { Sn_00a9f080* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } void fn_00aa6dcc(void*, int); }
static inline bool ck(int i) { if ((u32)i > 3) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 1996, "out of filter index (%d)", i); return 0; } return 1; }
void f_00a9f080(int id, int i, int m) { Sn_00a9f080* s = stub_00a9c84c(id, "SetFilterMode"); if (!s) return; if (!ck(i)) return; if ((u32)m > 4) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxsnd.c", 2039, "unknown fileter mode (%d)\n", m); return; } s->m_568[i] = m; fn_00aa6dcc(s->m_60, i + 26); }
// as ._Z10f_00a9f080iii 00a9f080
