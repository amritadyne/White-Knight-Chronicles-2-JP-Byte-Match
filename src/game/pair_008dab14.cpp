#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_008da9a0(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } } extern "C" void fn_008dcb70(void*, int); struct Q { char p[4424]; u64 f; }; struct S { char p[36]; Q* q; char r[84]; int z; };
extern "C" int fn_008dab14(S* s, void* a, int k) { stub_008da9a0(s, k); s->z = 0; s->q->f |= 1ULL << 38; fn_008dcb70(s->q, 1); return 1; }
