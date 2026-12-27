#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_009ac56c(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } extern "C" void fn_00bc90e0(void*, int); struct S { char p[28]; int i28, y, i36, i40; u16 h44, h46; union { u8 b; struct { u32 z : 8, f : 3, x : 21; }; }; };
extern "C" void fn_009ad5b4(S* s) { stub_009ac56c(s); s->i28 = 0; s->f = 0; s->h44 = 0; s->i36 = 0; fn_00bc90e0(s, 1); s->h46 = 0; s->b = 0; s->i40 = 0; }
