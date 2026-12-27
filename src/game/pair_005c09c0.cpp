#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_005c099c(void* p0, u8 p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } struct S { void* a; }; extern "C" u8 fn_005c09c0(S* s, u8 k) { return stub_005c099c(s->a, k); }
