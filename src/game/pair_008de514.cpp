#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_008de450(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } struct Q { char p[4424]; union { u64 f; struct { u64 h : 25, b : 1, l : 38; }; }; }; struct S { char p[36]; Q* q; };
extern "C" int fn_008de514(S* s, int, int x) { stub_008de450(s, x); s->q->b = 1; return 1; }
