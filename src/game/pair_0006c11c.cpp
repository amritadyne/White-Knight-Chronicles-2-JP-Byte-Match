#include "wkc2.h"
inline void slp(u32 us) { register u64 a __asm__("3") = us; register u64 n __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(a), "+r"(n) : : "0","4","5","6","7","8","9","10","12","lr","ctr","cr0","cr1","cr5","cr6","cr7","memory"); }
struct GA { char p[3586]; char a[128]; char b[130]; char c[4336]; void* k8180; }; GA g_01499338; extern const char* g_0141f48c[]; extern const char* g_0141f4ac[]; extern "C" { int fn_0105a7a8(int, u32, void*); int fn_0105a688(char*); int fn_0105a6e8(void*, void*); int fn_0003696c(); }
extern "C" static void __attribute__((noinline)) stub_0006b488(void) { __asm__ volatile ("" : : ); }
extern "C" static u32 __attribute__((noinline)) stub_0006a2c0(void) { u32 r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" static void __attribute__((noinline)) stub_0006b444(void) { __asm__ volatile ("" : : ); }
extern "C" static void __attribute__((noinline)) stub_0006aee0(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0006aaf4(void* p0, u32 p1, char* p2, const char* p3, const char* p4, const char* p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); }
extern "C" static int __attribute__((noinline)) stub_0006aa60(void) { int r; __asm__ volatile ("" : "=r"(r) : ); return r; }
extern "C" int fn_0006c11c() { stub_0006b488(); int r = fn_0105a7a8(3, stub_0006a2c0(), g_01499338.c); if (r < 0) { stub_0006b444(); return r; } int z = 0; if (r != 2) { char b[128]; z = fn_0105a688(b); if (z >= 0 && g_01499338.k8180) { const char* p = fn_0003696c() == 0 ? "/app_home/PS3_GAME" : "/dev_bdvd/PS3_GAME"; stub_0006aee0(g_01499338.k8180, 3); for (s64 i = 0; i != 3; i++) stub_0006aaf4(g_01499338.k8180, i, b, g_0141f48c[i], p, g_0141f4ac[i]); while (stub_0006aa60() == 1) slp(1000); } } fn_0105a6e8(g_01499338.a, g_01499338.b); stub_0006b444(); return z; }
