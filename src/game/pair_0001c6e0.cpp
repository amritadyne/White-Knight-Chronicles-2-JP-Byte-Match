#include "wkc2.h"
#include "wkc2.h"
struct S; struct P { char z[8]; u32 f; char z1[60]; int t; };
extern "C" { static P* __attribute__((noinline)) stub_000197e4(S* p0, int p1) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static P* __attribute__((noinline)) stub_0001983c(S* p0, int p1) { P* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" void __attribute__((noinline)) stub_0001c0e0(S* s, P* p, float a, float b) { __asm__ volatile ("" : : "r"(s), "r"(p), "f"(a), "f"(b)); }
extern "C" void fn_0001c6e0(S* s, int id, float f) { P* p = stub_000197e4(s, id); if (!p) { p = stub_0001983c(s, id); if (!p) return; } p->t = 0; stub_0001c0e0(s, p, 1.0f, f); p->f |= 4; }
