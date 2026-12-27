#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Vm { int z0; int m_4; int m_8; char z12[52]; int m_64, m_68; char z72[52]; int m_124; int m_128; int m_132[1]; }; extern Vm g_01534ce0_; extern "C" { void fn_00a935d8(float); void fn_00a92520(); void fn_00a91634(); }
static int __attribute__((noinline)) stub_00a7d5a4(int, const char*, int, int*, int*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
extern "C" int fn_00a7d5a4(int, const char*, int, int*, int*);
int f(const char* n, int k) { int a, b; if (!fn_00a7d5a4(g_01534ce0_.m_124, n, k, &a, &b)) { if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3.c", 4625, "unknown output parameter name (%s)\n", n); return 0; } fn_00a92520(); g_01534ce0_.m_128 |= 1 << a; g_01534ce0_.m_132[a] = b; fn_00a91634(); return 1; }
// as ._Z1fPKci 00a897bc
