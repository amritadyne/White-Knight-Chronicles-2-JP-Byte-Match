#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_002bdba4(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } extern "C" void fn_002d7134(void*, u64);
struct S { char p[24]; u64 t; };
extern "C" void fn_002c18ec(S* s, u64 x) { stub_002bdba4(s); fn_002d7134(s, x - s->t); }
