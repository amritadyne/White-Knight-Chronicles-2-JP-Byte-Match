#include "wkc2.h"
#include "wkc2.h"
struct V { u32 k; u32 m; };
extern "C" { static void __attribute__((noinline)) stub_001d52a8(void* p0, V* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_001d5c70(void* p, u32 k, const char* s) { V v; v.k = k; v.m = 0; for (; *s; s++) { int c = *s; if (c >= 97 && c <= 122) v.m |= 1 << (c - 97); else if (c >= 65 && c <= 70) v.m |= 1 << (c - 39); } stub_001d52a8(p, &v); }
