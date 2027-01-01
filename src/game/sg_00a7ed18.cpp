#include "wkc2.h"
struct P_00a7ed18 { u32 z[4]; u32 m_16, m_20; u32 m_24, m_28; u32 y[6]; const void* m_56; u32 m_60; u8 m_64, m_65; u32 x[13]; void* m_120; };
struct R_00a7ed18 { char z[64]; u8 m_64; u32 m_68, m_72, m_76, m_80, m_84, m_88; };
extern int g_0141b690_[]; extern u32 g_0143156c_[];
extern "C" { void fn_00a40114(void*, u8); void fn_00a401b4(void*, u16); void fn_00a402a4(void*, u32); u32 fn_00a2e494(); u32 fn_00a52c10(void*, void*, u16, int); void* fn_00bc80a0(void*, int, u32); void* fn_00bc8580(void*, const void*, u32);
u32 fn_00a5e5f8(int); void fn_00a5ec70(R_00a7ed18*, u32); int fn_00a5e79c(R_00a7ed18*, P_00a7ed18*); char* fn_00bcdd30(const char*, int); void* fn_00ac8bac(char*);
int fn_00a971cc(int, int, void*); int fn_00a7e87c(void*); static int __attribute__((noinline)) stub_00a7eab8(void*, void*, void*) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; } int fn_00aa5d44(u32, const char*, int, const char*, ...); }
int f_00a7ed18(int a, int b, void* d, void* e) { int n = fn_00a971cc(a, b, 0); if (n >= 0) { void* c = __builtin_alloca(n); if (n == fn_00a971cc(a, b, c)) { int q = stub_00a7eab8(c, d, e) == 0; return q ^ 1; } } if (g_0141b690_[0] & 1) fn_00aa5d44(g_0143156c_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbus.c", 1855, "unknown bus setup request (%d,%d)\n", a, b); return 0; }
// as ._Z10f_00a7ed18iiPvS_ 00a7ed18
