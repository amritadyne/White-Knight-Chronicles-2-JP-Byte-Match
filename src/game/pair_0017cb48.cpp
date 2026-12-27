#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0017b7dc(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } extern "C" void fn_000acc48(void*); struct S { char p0[1052]; void* p; char q[184]; union { u64 w; struct { u64 z1 : 63, g : 1; }; u8 b[8]; struct { char y[7]; u8 z7 : 7, f8 : 1; }; }; };
extern "C" void fn_0017cb48(S* s) { if (s->p) { if (s->b[7] & 1) stub_0017b7dc(s); fn_000acc48(s->p); } s->g = 0; }
