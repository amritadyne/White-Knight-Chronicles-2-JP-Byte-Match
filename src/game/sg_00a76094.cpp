#include "wkc2.h"
struct Rg_00a76094 { char* volatile p; volatile u32 n; };
extern "C" { int fn_00a4163c(int, void*); int fn_00a4189c(int, void*); int fn_00a41278(int, void*, int); int fn_00a413ac(int, int); }
extern "C" { static int __attribute__((noinline)) stub_00a7338c(int, Rg_00a76094*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6cacc(int, Rg_00a76094*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6d5f8(int, Rg_00a76094*) { __asm__ volatile ("" : : : "memory"); return 0; } }
extern "C" { static int __attribute__((noinline)) stub_00a6d524(int, Rg_00a76094*) { __asm__ volatile ("" : : : "memory"); return 0; } }
static inline void ini(Rg_00a76094& r, char* p, u32 n) { r.p = p; r.n = n; }
void f_00a76094(int o, char** q) { char* p = *q; Rg_00a76094 r; ini(r, p, 172); stub_00a7338c(o, &r); r.n = 312; r.p = p + 172; stub_00a6cacc(o, &r); fn_00a4163c(o, 484 + p); fn_00a41278(o, p + 488, 21); fn_00a4189c(o, p + 509); fn_00a413ac(o, 2);  }
// as ._Z10f_00a76094iPPc 00a76094
