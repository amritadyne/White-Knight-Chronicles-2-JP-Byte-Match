#include "wkc2.h"
struct Bf { u32 a, b; }; struct Al { u32 z[8]; }; extern "C" { unsigned long fn_00bc8710(const char*); void fn_00a48df0(const char*, int, void*); u32 fn_00a41a38(Al*, void*, void*, int); void fn_00a48c4c(void*, int, const void*); }
static void __attribute__((noinline)) stub_00a48a20(Al*, Bf*) { __asm__ volatile ("" : : : "memory"); }
int f(u32 v, const void* o) { char k[24]; Al a; Bf b; if (!fn_00a41a38(&a, k, &a, 1)) return -1; b.b = 24; stub_00a48a20(&a, &b); b.a = v; fn_00a48c4c(k, 24, o); return 0; }
// as ._Z1fjPKv 00a48ba4
