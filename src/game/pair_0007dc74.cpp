#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_0007db58(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static void __attribute__((noinline)) stub_0007dc20(void* p0, int p1, u8 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } struct S { int p; };
extern "C" void fn_0007dc74(S* s, int k, u8 v) { if (!s->p || (u32)k >= stub_0007db58(s)) return; stub_0007dc20(s, k, v); }
