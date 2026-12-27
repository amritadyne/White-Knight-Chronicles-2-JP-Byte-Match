#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00595320(void* p0, u64 p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } } struct S { char p[224]; union { struct { char q[4]; u8 f[32]; }; struct { char q[4]; u8 f[32]; } t; }; };
extern "C" int fn_0059666c(S* s, u64 k, u8 v) { int b[32]; int n = stub_00595320(s, k, b); for (int i = 0; i < n; i++) s->f[b[i]] = v; return n; }
