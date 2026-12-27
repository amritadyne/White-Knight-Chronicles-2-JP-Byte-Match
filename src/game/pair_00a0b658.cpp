#include "wkc2.h"
struct R { char z[8]; u8 k; }; typedef void (*F)(int, int, u32); struct GT { char z[336]; F* f; int z1[2]; u32* a; }; extern GT g_0152e070; extern "C" { static R* __attribute__((noinline)) stub_00a0b4ac(int p0) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" void fn_00a0b658(u32 k, int n) { if (k > 255) return; R* r = stub_00a0b4ac(n); if (!r) return; F f = g_0152e070.f[r->k]; if (f) f(k, n, g_0152e070.a[r->k]); }
