#include "wkc2.h"
#include "wkc2.h"
struct T { u32 a[5]; int z[7]; }; struct S { char p0[276]; T t[8]; char p1[3124]; int k; };
extern "C" { static s8 __attribute__((noinline)) stub_0038ad14(S* p0, void* p1) { s8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" int fn_0038c08c(S* s, u32 k, int m, void* x) { if (m == 2 || m == 0 || (m == 3 && s->k >= 0)) { int i = stub_0038ad14(s, x); for (int j = 0; j < 5; j++) if (s->t[i].a[j] == k) return 1; } return 0; }
