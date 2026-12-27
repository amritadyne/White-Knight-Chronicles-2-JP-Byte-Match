#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_0059a05c(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" u32 fn_0059a068(void* s) { switch (stub_0059a05c(s)) { case 0: return 32; case 1: return 12; case 2: return 252; } return 0; }
