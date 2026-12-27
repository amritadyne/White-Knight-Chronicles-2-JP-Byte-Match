#include "wkc2.h"
struct S { void* p; u32 k; bool on; }; extern "C" { static void __attribute__((noinline)) stub_00034ce4(void* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" void fn_00034d48(S* s) { if (s->p && s->on) stub_00034ce4(s->p, s->k); s->p = 0; s->k = 0; s->on = 0; }
