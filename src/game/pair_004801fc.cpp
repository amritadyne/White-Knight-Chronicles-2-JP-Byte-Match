#include "wkc2.h"
struct E { char z[12]; u32 k; char z1[32]; }; struct T { char z[8]; int n; E* e; E* find(u64 k) { int hi = n - 1; int lo = 0; for (;;) { if (hi < lo) break; int m = lo + ((hi - lo + 1) >> 1); if (k == e[m].k) return &e[m]; if (k < e[m].k) hi = m - 1; else lo = m + 1; } return 0; } };
struct B { char z[28]; int n; u32* a; }; struct S { char z[200]; void* c; char z1[104]; B* b; };
extern "C" { u8 fn_0037a360(void*);
static T* __attribute__((noinline)) stub_0047f190(S* a0, u32 a1) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" E* fn_004801fc(S* s, u32 hi, u32 lo) { if (!s->c || !fn_0037a360(s->c)) return 0; B* b = s->b; if (!b) return 0; u32* a = (u32*)b->a; int n = b->n; if (!a || !n) return 0; if (!(hi | lo)) return 0; u64 k = ((u64)hi << 32) | lo;  u32* p = a; for (int i = 0; n != i; i++, p++) { T* t = stub_0047f190(s, *p); if (t) { E* e = t->find(k); if (e) return e; } } return 0; } }
