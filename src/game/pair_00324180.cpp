#include "wkc2.h"
#include "wkc2.h"
struct E { char z[27]; u8 f; char z1[2288]; }; struct B { char z[108]; E e[4]; }; struct T { char z[508]; B* b; }; struct S { int z; T* t; }; extern "C" void fn_00333694(E*);
extern "C" { static u8 __attribute__((noinline)) stub_00320950(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static E* __attribute__((noinline)) stub_00320684(S* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_00320ab4(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" int fn_00324180(S* s, int k) { B* b = s->t->b; if (!stub_00320950(s)) return 0; E* e = k == -1 ? stub_00320684(s) : &b->e[k]; if (e) { fn_00333694(e); if (!e->f) stub_00320ab4(s, k); } return 1; }
