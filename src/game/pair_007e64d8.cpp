#include "wkc2.h"
#include "wkc2.h"
struct E { s16 z, k, z1; }; struct S { char p0[4860]; E* p; u16 n; };
extern "C" { static u8 __attribute__((noinline)) stub_007e60c0(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_007e64d8(S* s) { u8 k = stub_007e60c0(s) ^ 1; s16 c = 0; for (int i = 0; i < s->n; i++) { E* e = &s->p[i]; if (e->k >= 0) if (e->k == k) c++; } return c; }
