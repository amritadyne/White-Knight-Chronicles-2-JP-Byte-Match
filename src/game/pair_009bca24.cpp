#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_009bc9ac(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } extern "C" { static u8 __attribute__((noinline)) stub_009bc9e0(void* p0, u16 p1, u32 p2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } } 
extern "C" int fn_009bca24(void* a, u16 b, u32 c, void* d) { int k = stub_009bc9ac(a, d); if (k == 0 || k == 3) return 0; if (k == 2 && c == 1) c = 2; return stub_009bc9e0(a, b, c); }
