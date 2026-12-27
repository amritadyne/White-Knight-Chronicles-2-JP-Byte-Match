#include "wkc2.h"
struct Rg_00a743b4 { char* p; u32 n; };
extern "C" { int fn_00a4163c(int, void*); int fn_00a4189c(int, void*); int fn_00a41278(int, void*, int); int fn_00a413ac(int, int); }
extern "C" { static int __attribute__((noinline)) stub_00a7338c(int, Rg_00a743b4*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6cacc(int, Rg_00a743b4*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6d5f8(int, Rg_00a743b4*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6d524(int, Rg_00a743b4*) { __asm__ volatile ("" : : : "memory"); return 0; } }
void f_00a743b4(int o, char** q) { char* p = *q; Rg_00a743b4 r; r.p = p; r.n = 172; stub_00a7338c(o, &r); fn_00a413ac(o, 4); fn_00a4163c(o, p + 176); fn_00a41278(o, p + 180, 21);  }
// as ._Z10f_00a743b4iPPc 00a743b4
