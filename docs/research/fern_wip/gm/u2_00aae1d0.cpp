#include "wkc2.h"
typedef long long s64;
extern int g_0141c3d0_[]; struct Er { char z[16]; const char* m_16; u32 m_20; int y[2]; int m_32; }; extern "C" { int fn_010589c8(const char*); int fn_01058ae8(const char*, const char*); int fn_010588e8(const char*); int fn_01058a88(const char*, int); }
static void __attribute__((noinline)) stub_00aacdf8(const char*, Er*) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00aad798(u32, const char*, char*, int) { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00aac7c8() { __asm__ volatile ("" : : : "memory"); }
static __attribute__((noinline)) void stub_00aad7d4(const char*, ...) { __asm__ volatile ("" : : : "memory"); }
s64 f(u32 a, int, Er* e) { char b[512]; char c[512]; if (g_0141c3d0_[0] & 8) stub_00aacdf8("Host rename", e); char* p = b; stub_00aad798(a, e->m_16, p, 512); char* q = c; stub_00aad798(a, (const char*)e->m_20, q, 512); stub_00aac7c8(); int r = fn_01058ae8(p, q); if (r) { if (g_0141c3d0_[0] & 8) stub_00aad7d4("Host rename (%X,%s,%s)\n", r, p, q); return -1; } return 0; }
// as ._Z1fjiP2Er 00aae1d0
