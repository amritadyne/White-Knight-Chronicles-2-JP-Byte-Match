#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_002ecba4(void* p0, u8 p1, u8 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } } struct S { char p[520]; u32 a[4]; };
extern "C" void fn_002ecd30(S* s, u8 i) { if ((u8)(i - 1) > 1) return; if (s->a[0] < s->a[i]) return; stub_002ecba4(s, 0, i); }
