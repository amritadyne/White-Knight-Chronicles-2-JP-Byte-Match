#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_009a0b98(void* a0, void* a1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_0099d530(void* a0, int a1, u32 a2, u8 a3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3)); return r; } }
struct SV { int t, v; }; struct G { int c; u8 k; char z[7]; void* m; }; extern "C" { extern G g_0152ddd8; int fn_00bc9020(SV*); void* fn_00bca9a0(SV*); }
extern "C" int fn_009a1498(SV* a, int n) { int id = fn_00bc9020(a); int k = 2; if (n > 1) k = stub_009a0b98(g_0152ddd8.m, fn_00bca9a0(a + 1)); stub_0099d530(g_0152ddd8.m, 0, id, k); stub_0099d530(g_0152ddd8.m, 1, id, k); stub_0099d530(g_0152ddd8.m, 2, id, k); stub_0099d530(g_0152ddd8.m, 3, id, k); g_0152ddd8.k = 2; return 1; }
