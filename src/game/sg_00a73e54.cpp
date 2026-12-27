#include "wkc2.h"
struct Rg_00a73e54 { char* p; u32 n; };
extern "C" { int fn_00a4163c(int, void*); int fn_00a4189c(int, void*); int fn_00a41278(int, void*, int); int fn_00a413ac(int, int); }
extern "C" { static int __attribute__((noinline)) stub_00a7338c(int, Rg_00a73e54*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6cacc(int, Rg_00a73e54*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6d5f8(int, Rg_00a73e54*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6d524(int, Rg_00a73e54*) { __asm__ volatile ("" : : : "memory"); return 0; } }
void f_00a73e54(int o, char** q) { char* p = *q; Rg_00a73e54 r; r.p = p; r.n = 172; stub_00a7338c(o, &r); fn_00a41278(o, p + 172, 256); fn_00a4163c(o, p + 428); fn_00a41278(o, p + 432, 21); fn_00a4189c(o, p + 453); fn_00a413ac(o, 2);  }
// as ._Z10f_00a73e54iPPc 00a73e54
