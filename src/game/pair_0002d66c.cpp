#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_0002d5e4(void* p0) { __asm__ volatile ("" :  : "r"(p0)); } struct S { u8 b[31]; u8 t; u32 a, b2, c, d, e, f; char p[8]; u32 g; }; extern "C" { void fn_0002d66c(S* s) { stub_0002d5e4(s); s->t = 0; __builtin_memset(s->b, 0, 31); s->a = 0; s->b2 = 0; s->g = 0; s->c = 0; s->d = 0; s->e = 0; s->f = 0; } }
