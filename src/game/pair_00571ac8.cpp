#include "wkc2.h"
#include "wkc2.h"
struct E { int z[2]; int a, b; int z1[6]; }; struct T { char z[25912]; E e[16]; };
extern "C" { static u8 __attribute__((noinline)) stub_0057018c(T** p0, int p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void fn_00571ac8(T** s, int i, u8* a, u8* b) { E* e = &(*s)->e[i]; if (a) *a = stub_0057018c(s, e->a); if (b) *b = stub_0057018c(s, e->b); }
