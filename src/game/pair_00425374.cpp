#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_00425324(void* p0, void* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" int fn_00425374(void* z) { u8 b[16]; if (!stub_00425324(z, b)) return 3; u8 r = 3; s8 m = 0; for (int i = 3; i < 9; i++) if ((s8)b[i] > m) { m = b[i]; r = i; } return r; }
