#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0011f1b4(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } extern "C" void fn_00125104();
struct L { union { u64 q; struct { int x, y; }; }; void (*f)(); int c; }; struct S { char p[16380]; u8 a, z; u16 b; };
extern "C" int fn_0011f44c(S* s) { L l; l.f = fn_00125104; s->a = -1; s->b = 0; l.q = 0; stub_0011f1b4(s, &l); return 1; }
