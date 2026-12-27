#include "wkc2.h"
#include "wkc2.h"
struct S;
extern "C" { static int __attribute__((noinline)) stub_002dabd8(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_002dac3c(S* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" u32 fn_002dac80(S* s, int k) { int n = stub_002dabd8(s); int i = 0; while (i != n) { u32 j = i++; if (stub_002dac3c(s, j) == k) return j; } return -1; }
