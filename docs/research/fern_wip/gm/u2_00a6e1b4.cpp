#include "wkc2.h"
struct Rg { char* p; u32 n; };
extern "C" int fn_00a4163c(int, void*);
static int __attribute__((noinline)) stub_00a6e14c(int, Rg*) { __asm__ volatile ("" : : : "memory"); return 0; }
void f(int o, char** q) { char* p = *q; Rg r; r.p = p; r.n = 28; stub_00a6e14c(o, &r); fn_00a4163c(o, p + 28); fn_00a4163c(o, p + 32); fn_00a4163c(o, p + 36); }
// as ._Z1fiPPc 00a6e1b4
