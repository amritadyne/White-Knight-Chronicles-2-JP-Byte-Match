#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_009a5cec(void* a0, u32 a1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
struct S { char z[20484]; u32 x; };
extern "C" void fn_009a5d40(S* s) { for (;;) { u32 x = s->x + 16; if (x > 0x1ffffff) s->x = 0x1000000; else s->x = x; if (stub_009a5cec(s, s->x)) return; } }
