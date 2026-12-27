#include "wkc2.h"
struct S24 { u32 z[6]; }; struct Bf { S24* a; u32 b; };
static long long __attribute__((noinline)) stub_00a47f80(void*, Bf*) { long long r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
void f(void* p, S24** q) { Bf b; S24* v = *q; b.b = 24; for (long long i = 0; i != 2; i++) { b.a = &v[i]; stub_00a47f80(p, &b); } }
// as ._Z1fPvPP3S24 00a47fa4
