#include "wkc2.h"
struct P { u8 a, b, f; }; struct S { P* p; };extern "C" { static u8 __attribute__((noinline)) stub_005c09c0(S* p0, u8 p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" u32 fn_005c1c94(S* s) { u32 c = 0; for (int i = 0; i < 8; i++) if (stub_005c09c0(s, i)) c++; int f = s->p->f; for (int i = 0; i < 5; i++) c += (f >> i) & 1; return c; }
