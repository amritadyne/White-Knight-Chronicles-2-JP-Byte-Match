#include "wkc2.h"
#include "wkc2.h"
struct B { u8 b[8]; }; struct E { B b; char z[48]; };
extern "C" int __attribute__((noinline)) stub_005c621c(void* s, E* a) { int r; asm volatile("" : "=r"(r) : "r"(s), "r"(a) : "memory"); return r; }
extern "C" u32 fn_005c64d8(void* s, B* o) { E b[48]; int n = stub_005c621c(s, b); for (int i = 0; i != n; i++) o[i] = b[i].b; return n; }
