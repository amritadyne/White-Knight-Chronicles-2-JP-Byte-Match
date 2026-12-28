#include "wkc2.h"
#include "wkc2.h"
struct HP { char z[100]; void* p; }; struct M5 { char z[20]; u32 n; }; struct G5 { char z[444]; u8 k; }; struct GG { GG() {} int z; G5* p; }; extern GG g_014c7440;
extern "C" { static HP* __attribute__((noinline)) stub_00133444(G5* p0) { HP* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static M5* __attribute__((noinline)) stub_001315f8(u8 p0) { M5* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_001315e4(G5* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { void* fn_00031c3c(HP*, u32, int, int); void fn_00bc2f30(void*, int, u32); u32 fn_00030418(HP*); }
extern "C" void* fn_001353d4(u32 n) { HP* h = stub_00133444(g_014c7440.p); void* r = 0; void* p = fn_00031c3c(h, n, 16, 0); if (p) { fn_00bc2f30(p, 0, n); r = h->p; M5* m = stub_001315f8(g_014c7440.p->k); if (m && fn_00030418(h) < m->n) stub_001315e4(g_014c7440.p); } return r;}
