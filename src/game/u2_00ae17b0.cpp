extern "C" void stub_any();
#include "wkc2.h"
struct C_00ae17b0;
extern "C" { static __attribute__((noinline)) void stub_fn_00ae1560(C_00ae17b0* a0, const void* a1, u32 a2) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void stub_fn_00ae16d0(C_00ae17b0* a0) { __asm__ volatile("" : : "r"(a0) : "memory"); stub_any(); } }
extern "C" u32 fn_00bc8710(const char*);
void f_00ae17b0(C_00ae17b0* c, const char* s, int up) { if (up) { while (*s) { u8 k = *s++; if ((u8)(k - 97) <= 25) k -= 32; stub_fn_00ae1560(c, &k, 1); } } else stub_fn_00ae1560(c, s, fn_00bc8710(s)); stub_fn_00ae16d0(c); }
// as ._Z10f_00ae17b0P10C_00ae17b0PKci 00ae17b0
