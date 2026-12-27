#include "wkc2.h"
struct At_00a928e4 { int a, b; u8 c; }; extern "C" { void* fn_00aa6780(int, int); int fn_0105afe8(void*, At_00a928e4*); }
extern "C" { static void __attribute__((noinline)) stub_00a92840(void*) { __asm__ volatile ("" : : : "memory"); } }
void* f_00a928e4() { At_00a928e4 t; t.a = 2; t.c = 0; t.b = 16; void* p = fn_00aa6780(24, 1); if (!p || fn_0105afe8(p, &t) != 0) { stub_00a92840(p); p = 0; } return p; }
// as ._Z10f_00a928e4v 00a928e4
