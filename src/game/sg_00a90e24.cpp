#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
typedef long long s64; struct Th_00a90e24 { s64 m_0; u32 a, b; }; extern "C" { Th_00a90e24* fn_00aa6780(int, int); int fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00a90f70(); }
extern "C" { static void __attribute__((noinline)) stub_00a9064c(Th_00a90e24*) { __asm__ volatile ("" : : : "memory"); } }
Th_00a90e24* f_00a90e24(const char* nm, u32 fn, u32 arg, int pr, int sz) { if (sz <= 0) sz = 16384; Th_00a90e24* h = (Th_00a90e24*)fn_00aa6780(16, 1); if (h) { h->a = fn; h->b = arg; int r = fn_0105af68(&h->m_0, fn_00a90f70, (int)h, pr, sz, 1, nm); if (r == 0) return h; if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3ps3.c", 226, "failed to create thread (%s)\n", nm); } else { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3ps3.c", 217, "can't allocate thread buffer (%s)\n", nm); } stub_00a9064c(h); return 0; }
// as ._Z10f_00a90e24PKcjjii 00a90e24
