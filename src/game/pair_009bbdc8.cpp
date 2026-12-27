#include "wkc2.h"
static struct { signed char q[12]; int n, m; } g; extern "C" { static void* __attribute__((used)) stub_anchor_g009bbdc8(int i) { ((char*)&g)[i] = i; return &g; } }
extern "C" int fn_0105a8c8(u32, u32, int, int, int); extern "C" { static int __attribute__((noinline)) stub_009bbc8c(s64 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static void __attribute__((noinline)) stub_009bbd60() { __asm__ volatile ("" : : ); } } 
extern "C" int fn_009bbdc8(u64 a) { u32 p = stub_009bbc8c(a); __typeof__(g.n) x_0 = g.n; if (x_0 > 14) { stub_009bbd60(); g.n = 0; } g.n++; g.m = g.m + 1; return fn_0105a8c8(p, a, 256, 1, 1);}
