#include "wkc2.h"
extern "C" { static u32 __attribute__((noinline)) stub_0007db58(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static u8 __attribute__((noinline)) stub_0007db60(void* p0, int p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } struct S { int p; };
extern "C" int fn_0007dba0(S* s, int k) { if (!s->p || (u32)k >= stub_0007db58(s)) return 0; return stub_0007db60(s, k); }
