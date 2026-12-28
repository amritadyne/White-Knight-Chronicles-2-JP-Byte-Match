#include "wkc2.h"
extern int g_0141c3d0_[]; struct Er { char z[16]; const char* m_16; u32 m_20; int y[2]; int m_32; }; extern "C" { void fn_00aacdf8(const char*, Er*); void fn_00aad798(u32, const char*, char*, int); void fn_00aad7d4(const char*, long long); }
static int __attribute__((noinline)) stub_00aad9d4(char*, u32, int) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
long long f(u32 a, int, Er* e) { char b[512]; if (g_0141c3d0_[0] & 8) fn_00aacdf8("Host enument", e); fn_00aad798(a, e->m_16, b, 512); int r = stub_00aad9d4(b, e->m_20, e->m_32); if (r < 0) { if (g_0141c3d0_[0] & 8) fn_00aad7d4("Host enument (%X)\n", r); return -1; } return r; }
// as ._Z1fjiP2Er 00aadeb8
