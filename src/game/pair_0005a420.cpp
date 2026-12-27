#include "wkc2.h"
struct Y { char z[52]; int b; u32 c; }; struct Z { char z[48]; u32 v; };
extern "C" { static void* __attribute__((noinline)) stub_0004c184(void* a0, void* a1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static Y* __attribute__((noinline)) stub_0004bc20(void* a0, void* a1) { Y* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
extern "C" { static Z* __attribute__((noinline)) stub_00057c30(void* a0, void* a1, Y* a2, u32 a3, Y* a4, s64 a5) { Z* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00059608(void* a0, Y* a1, Z* a2, int a3) { __asm__ volatile ("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3)); } }
extern "C" u32 fn_0005a420(void* s, void* a, void* b, int k) { void* x = stub_0004c184(s, a); if (!x) return 0; Y* y = stub_0004bc20(x, b); if (!y) return 0; Z* z = stub_00057c30(s, x, y, y->c, y, k); stub_00059608(s, y, z, y->b); return z->v; }
