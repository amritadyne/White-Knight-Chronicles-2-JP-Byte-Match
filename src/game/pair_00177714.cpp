#include "wkc2.h"
struct E { int a; u32 b; }; struct S { S() {} char p[60]; int x; char q[1268]; u32 a : 31, b : 1; u32 e; };extern "C" { static int __attribute__((noinline)) stub_001767ac(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } 
extern "C" int fn_00177714(S* s, E* e) { int r = 0; if (e) { r = 1; if (stub_001767ac(s)) { s->x = 0; s->b = 0; } s->e = e->b; } else s->e = 0; return r; }
