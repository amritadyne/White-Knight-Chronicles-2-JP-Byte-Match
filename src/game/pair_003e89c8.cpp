#include "wkc2.h"
#include "wkc2.h"
struct V { V() {} int z; void* a; u8 k; };
extern "C" { static int __attribute__((noinline)) stub_003e895c(void* p0, void* p1, int p2, void* p3, int p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_003e4a6c(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_003e73d8(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" int fn_003e89c8(void* s, V* v, int a, void* b) { if (!v) return 0; void* p = v->a; switch (v->k) { case 80: case 81: case 82: case 83: return stub_003e73d8(s, p, 1) != 0; case 128: case 129: case 130: return 0 != stub_003e4a6c(s, p, 1);} return stub_003e895c(s, p, a, b, 1) != 0; }
