#include "wkc2.h"
extern int g_0141b690_[]; extern u32 g_0143156c_[]; extern u32 g_01431570_[]; extern "C" int fn_00aa5d44(u32, const char*, int, const char*, ...);
struct Cx_00a8a16c { void* m_0; int m_4, m_8, m_12; vector float m_16[1]; }; extern "C" void* fn_00aa6780(int, int);
extern "C" { static void __attribute__((noinline)) stub_00a89d50(void*) { __asm__ volatile ("" : : : "memory"); } }
Cx_00a8a16c* f_00a8a16c(int a, int n) { Cx_00a8a16c* c = (Cx_00a8a16c*)fn_00aa6780(n + 16, 1); if (c) { *(vector float*)c = (vector float){0, 0, 0, 0}; c->m_0 = c->m_16; c->m_4 = n; c->m_8 = 0; c->m_12 = a; return c; } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxps3.c", 4202, "failed to create command context\n"); stub_00a89d50(0); return 0; }
// as ._Z10f_00a8a16cii 00a8a16c
