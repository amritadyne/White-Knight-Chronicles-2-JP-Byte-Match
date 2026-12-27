#include "wkc2.h"
struct Bf { u32 a, b; }; struct Al { u32 z[8]; }; extern "C" { unsigned long fn_00bc8710(const char*); void fn_00a48df0(const char*, int, void*); u32 fn_00a41a38(Al*, void*, void*, int); void fn_00a48c4c(void*, int, const void*); }
static void __attribute__((noinline)) stub_00a48a20(Al*, Bf*) { __asm__ volatile ("" : : : "memory"); }
int f(const char* s, u32 v) { char k[24]; Al a; Bf b; fn_00a48df0(s, (int)fn_00bc8710(s), k); if (!fn_00a41a38(&a, k, &a, 2)) return -1; b.a = v; b.b = 24; stub_00a48a20(&a, &b); return 0; }
// as ._Z1fPKcj 00a48af8
