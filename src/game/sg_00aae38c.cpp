#include "wkc2.h"
typedef long long s64;
extern int g_0141c3d0_[]; struct Er_00aae38c { char z[16]; const char* m_16; u32 m_20; int y[2]; int m_32; }; extern "C" { int fn_010589c8(const char*); int fn_01058ae8(const char*, const char*); int fn_010588e8(const char*); int fn_01058a88(const char*, int); }
extern "C" { static void __attribute__((noinline)) stub_00aacdf8(const char*, Er_00aae38c*) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00aad798(u32, const char*, char*, int) { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static void __attribute__((noinline)) stub_00aac7c8() { __asm__ volatile ("" : : : "memory"); } }
extern "C" { static __attribute__((noinline)) void stub_00aad7d4(const char*, ...) { __asm__ volatile ("" : : : "memory"); } }
s64 f_00aae38c(u32 a, int, Er_00aae38c* e) { char b[512]; if (g_0141c3d0_[0] & 8) stub_00aacdf8("Host mkdir", e); char* p = b; stub_00aad798(a, e->m_16, p, 512); stub_00aac7c8(); int r = fn_01058a88(p, 448); if (r) { if (g_0141c3d0_[0] & 8) stub_00aad7d4("Host mkdir (%X,%s)\n", r, p); return -1; } return 0; }
// as ._Z10f_00aae38cjiP11Er_00aae38c 00aae38c
