#include "wkc2.h"
struct A { u64 a[5]; }; struct E { int z[12]; int v; };extern "C" __attribute__((noinline)) E* stub_0048bc24(A a) { asm volatile("" : : "r"(&a)); return 0; }

extern "C" E* fn_0048bd54(A a, int x) { E* e = stub_0048bc24(a); if (e) e->v = x; return e; }
