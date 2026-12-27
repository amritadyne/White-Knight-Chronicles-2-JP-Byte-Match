#include "wkc2.h"
#include "wkc2.h"
struct I { u8 p; u16 k; void* a; void* b; void* c; void set(u8 q, u16 l, void* x, void* y, void* w) { p = q; k = l; a = x; b = y; c = w;} }; struct E { E* nx; I i; };
extern "C" { static E* __attribute__((noinline)) stub_000be32c(void* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static int __attribute__((noinline)) stub_000be438(void* p0, void* p1, E* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } }
extern "C" int fn_000be528(void* s, u16 k, void* q, void* a, void* b, void* c, u8 p) { if (q != 0) { E* e = stub_000be32c(s); if (e) { e->i.set(p, k, a, b, c); stub_000be438(s, q, e); return 1; } } return 0; }
