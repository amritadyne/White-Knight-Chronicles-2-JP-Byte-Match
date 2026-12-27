#include "wkc2.h"
#include "wkc2.h"
extern "C" void* fn_00031c3c(void*, u32, u32, int);
extern "C" { static void* __attribute__((noinline)) stub_0002b45c(int p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" void* fn_0002bb70(u32 n, u32 a) { if (n < a && n < 16) n = 16; return fn_00031c3c(stub_0002b45c(0), n, a, 0); }
