#include "wkc2.h"
extern "C" void fn_00bc80a0(void*, int, int); struct S { char p[6400]; union { struct { u64 z : 1, a : 1, x : 4, c : 1, d : 1, y : 56; }; struct { u16 w; u16 b; }; }; int i0, i1; };extern "C" { static void __attribute__((noinline)) stub_0089fc18(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } 
extern "C" int fn_0089fd00(S* s) { fn_00bc80a0(s, 0, 6400); s->a = 0; s->b = 0; s->c = 0; s->d = 0; s->i0 = 0; s->i1 = 0; stub_0089fc18(s, 1); return 0; }
