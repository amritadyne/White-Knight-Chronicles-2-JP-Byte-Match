#include "wkc2.h"
struct AG { u32 a, b; }; struct QQ { u32 b; u32* p; void* at() { return (void*)(*p + b); } }; struct AA { u32 a; QQ q; };
extern "C" { int fn_00041b4c(AG*); float fn_00041b94(AG*); const char* fn_00041bd0(AG*); u32 fn_00bc37b0(const char*); u32 fn_00bc4e30(void*, u32); u32 fn_00bc4e40(void*); }
struct RH { int k0; void* bs() { return k0 ? ((AA*)k0)->q.at() : 0; } };
struct M { u32 k0; void* k4; u16 k8; }; extern M g_014dc1c8;
extern "C" static void __attribute__((noinline)) stub_001daee8(void* p0, const char* p1, const char* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_001da6b4(void* p0, const char* p1, const char* p2, u32 p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }
extern "C" static void __attribute__((noinline)) stub_001db714(void* p0, const char* p1, const char* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static int __attribute__((noinline)) stub_001cfa30(const char* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_001dbf40(AG* a, int n) { const char* x = fn_00041bd0(a++); const char* y = fn_00041bd0(a++); M& m = g_014dc1c8; switch (m.k8) { case 1: stub_001db714(m.k4, x, y); break; case 2: stub_001daee8(m.k4, x, y); break; case 4: if (n == 3) { u32 k = stub_001cfa30(fn_00041bd0(a)); if (k != 13) stub_001da6b4(m.k4, x, y, k); } break; } return 1; }
