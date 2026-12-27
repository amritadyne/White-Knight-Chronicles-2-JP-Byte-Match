#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0059b5b4(void* p0, u64 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" u64 fn_0059b7ec(void* s, u32* o) { u64 r = 0; u32 n = *o; if (n) { r = n; stub_0059b5b4(s, r); } return r; }
