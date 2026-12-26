extern "C" void stub_any();
#include "wkc2.h"
struct C;
extern "C" { static __attribute__((noinline)) void fn_00ae1560(C* a0, const void* a1, u32 a2) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void fn_00ae16d0(C* a0) { __asm__ volatile("" : : "r"(a0) : "memory"); stub_any(); } }
extern "C" u32 fn_00bc8710(const char*);
void f(C* c, const char* s, int up) { if (up) { while (*s) { u8 k = *s++; if ((u8)(k - 97) <= 25) k -= 32; fn_00ae1560(c, &k, 1); } } else fn_00ae1560(c, s, fn_00bc8710(s)); fn_00ae16d0(c); }
// as ._Z1fP1CPKci 00ae17b0
