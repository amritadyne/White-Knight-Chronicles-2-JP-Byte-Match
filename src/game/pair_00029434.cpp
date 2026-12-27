#include "wkc2.h"
#include "wkc2.h"
struct GF { char z[84]; int n; }; extern GF g_01414198;
extern "C" { static bool __attribute__((noinline)) stub_00029290(void* p0, void* p1, void* p2, int p3, int p4) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; } }
extern "C" u32 fn_00029434(void* a, void* b, void* c) { for (int i = 0; i < g_01414198.n; i++) if (stub_00029290(a, b, c, 7, i)) return (i << 16) | 0x7000000; return -1; }
