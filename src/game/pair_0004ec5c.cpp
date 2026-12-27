#include "wkc2.h"
#include "wkc2.h"
struct E { char z[20]; u32 f : 29; u32 g : 3; };
extern "C" { static E* __attribute__((noinline)) stub_0004eb20(void* p0, int p1, int p2, int p3) { E* r; return r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3));} }
extern "C" int fn_0004ec5c(void* m, s16 a, int b, int c, u32 f, u16 on) { E* e = stub_0004eb20(m, a, b, c); if (e == 0) return 0; if (on) e->f |= f; else e->f &= ~f; return 1; }
