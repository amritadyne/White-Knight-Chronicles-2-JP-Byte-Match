#include "wkc2.h"
extern "C" bool fn_005c8f8c(void*, u8); extern "C" static void* __attribute__((noinline)) stub_0055327c() { void* r; __asm__ volatile ("" : "=r"(r) : ); return r; } extern "C" { u32 fn_00553788(u8* d, u32 n) { void* p = stub_0055327c(); u32 c = 0; if (p) for (int i = 1; i <= 12; i++) { if (c > n) break; if (fn_005c8f8c(p, i)) { d[c] = i; c++; } } return c; } }
