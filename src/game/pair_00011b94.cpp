#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_000113a4(void* p0) { __asm__ volatile ("" : : "r"(p0)); } } struct S { char p[91500]; int z; char q[2408]; u32 a; int b, c; char r[16]; u32 d; int e, f, g; }; extern "C" void fn_00011b94(S* s) { if (s->a > s->d) { s->a = s->d; s->b = s->e; s->c = s->f; s->z = s->g; stub_000113a4(s); } }
