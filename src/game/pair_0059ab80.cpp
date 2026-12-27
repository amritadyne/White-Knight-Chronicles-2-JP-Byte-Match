#include "wkc2.h"
struct P { u8 b; }; struct S { P* p; };extern "C" { static int __attribute__((noinline)) stub_0059a0f4(S* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } extern "C" { static s8 __attribute__((noinline)) stub_0059a1c4(S* p0) { s8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" float fn_0059ab80(S* s) { if (s->p->b) return 0.0f; if (stub_0059a0f4(s) != 0x2C1D68F5) return 0.0f; return (float)stub_0059a1c4(s) / 100.0f; }
