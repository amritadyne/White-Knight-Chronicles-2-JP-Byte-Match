#include "wkc2.h"
#include "wkc2.h"
struct E { char z[9]; u8 k; char z1[2]; int a, b; };
extern "C" { static int __attribute__((noinline)) stub_0045ef34(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static E* __attribute__((noinline)) stub_00468a20(void* p0, u32 p1, int p2) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" int fn_00468ac8(void* s) { int n = stub_0045ef34(s); for (int i = 0; i != n; ++i) { E* e = stub_00468a20(s, i, 1); if (e && e->k == 10) { e->a = 0; e->b = 0;} } return 1; }
