#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_005f1c90(void* p0, int p1, int p2, long long p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } } struct O { O() {} char p[36]; u32 f36; char q[2350]; u16 a, b; }; struct S { S() {} char p[4168]; O* o; char q[156]; long f4328; signed char r[112]; long k, old; };
extern "C" u8 fn_005f2500(S* s, int a, s64 b, int x, int y, u32 z) { O* o; int id; id = s->f4328;
s->old = s->k; o = s->o;
s->o->a = x;
s->o->f36 = z;
s->k = 13;
s->o->b = y;
return stub_005f1c90(s, s->f4328, a, b);}
