#include "wkc2.h"
extern int g_0141b690_[]; extern void *g_0143156c_[], *g_01431570_[]; extern "C" void fn_00aa5d44(void*, const char*, int, const char*, ...);
typedef long long s64; struct Th { s64 m_0; u32 a, b; }; extern "C" { void* fn_00aa6780(int, int); bool fn_0105af68(s64*, void (*)(), int, int, u32, int, const char*); void fn_00a90f70(); }
static void __attribute__((noinline)) stub_00a9064c(Th*) { __asm__ volatile ("" : : : "memory"); }
Th* f(const char* nm, u32 fn, u32 arg, int pr, int sz) { if (sz <= 0) sz = 16384; int q = (int)fn_00aa6780(16, 1); Th* h = (Th*)q; if (!q) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3ps3.c", 217, "can't allocate thread buffer (%s)\n", nm); goto x; } h->b = arg; h->a = fn; if (fn_0105af68(&h->m_0, fn_00a90f70, q, pr, sz, 1, nm) != 0) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3ps3.c", 226, "failed to create thread (%s)\n", nm); goto x; } return h; x: stub_00a9064c(h); return 0; }
// as ._Z1fPKcjjii 00a90e24
