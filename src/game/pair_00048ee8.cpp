#include "wkc2.h"
#include "wkc2.h"
struct E { char z[48]; u32 id; int z1[4]; E* up; };
extern "C" { static int __attribute__((noinline)) stub_00048e8c(u32 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" E* fn_00048ee8(void* m, E* a, E* b) { if (!a) return 0; if (!b) return 0; int k = stub_00048e8c(b->id); E* e = a; for (;;) { E* p = e->up; if (!p || k != stub_00048e8c(p->id)) return e; e = p; } }
