#include "wkc2.h"
struct At { int a, b; u8 c; char z[20]; }; extern "C" { void* fn_00aa6780(int, int); int fn_0105afe8(void*, At*); }
static void __attribute__((noinline)) stub_00a92840(void*) { __asm__ volatile ("" : : : "memory"); }
void* f() { At t; t.a = 2; t.b = 16; t.c = 0; void* p = fn_00aa6780(24, 1); if (p && fn_0105afe8(p, &t) == 0) return p; stub_00a92840(p); return 0; }
// as ._Z1fv 00a928e4
