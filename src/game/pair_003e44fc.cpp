#include "wkc2.h"
#include "wkc2.h"
struct C { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual int f(); }; struct S { S() {} char z[22]; u16 n; };
extern "C" { static C* __attribute__((noinline)) stub_003e447c(S* p0, u16 p1) { C* r; return r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1));} }
extern "C" C* fn_003e44fc(S* s, int k) { for (int i = 0; i < s->n; i++) { C* c = stub_003e447c(s, i); if (c && c->f() == k) return c; } return 0; }
