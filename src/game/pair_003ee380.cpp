#include "wkc2.h"
#include "wkc2.h"
struct B { int z[2]; u8 k; }; struct S { char z[22]; u16 n; };
extern "C" { static void* __attribute__((noinline)) stub_003e447c(S* p0, u16 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static B* __attribute__((noinline)) stub_003ea758(void* p0) { B* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_003ee380(S* s) { u16 c = 0; int n = s->n; for (int i = 0; i != n; i++) { void* q = stub_003e447c(s, i); if (q) { B* b = stub_003ea758(q); if (b) if (b->k == 17) c++; } } return c; }
