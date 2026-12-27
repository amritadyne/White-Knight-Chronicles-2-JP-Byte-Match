#include "wkc2.h"
#include "wkc2.h"
struct E { char z[176]; u32 a[4]; };
extern "C" { static E* __attribute__((noinline)) stub_003c9dc0(void* p0, u16 p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_003c9bc8(E* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" E* fn_003c9e58(void* s, u32 k) { int i = 0; E* e = stub_003c9dc0(s, 0); while (e) { int n = stub_003c9bc8(e); for (int j = 0; j != n; ++j) if (k == e->a[j]) return e; i++; e = stub_003c9dc0(s, i); } return e; }
