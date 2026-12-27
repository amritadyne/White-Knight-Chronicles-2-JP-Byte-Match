#include "wkc2.h"
#include "wkc2.h"
extern "C" float __attribute__((noinline)) stub_00048d4c(void* m, int k) { __asm__ volatile ("" : : "r"(m), "r"(k)); return 0; }
extern "C" void __attribute__((noinline)) stub_00048d34(void* m, int k, float f) { __asm__ volatile ("" : : "r"(m), "r"(k), "f"(f)); }
extern "C" void fn_00048d64(void* m, int k, float f) { f += stub_00048d4c(m, k); if (f >= 6.28318548f) f -= 6.28318548f; else if (f <= -6.28318548f) f += 6.28318548f; stub_00048d34(m, k, f); }
