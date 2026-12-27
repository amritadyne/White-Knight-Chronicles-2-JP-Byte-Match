#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct D5 { char z[14716]; int k; }; struct S { S() {} char p0[588]; D5* d; char p1[156]; u32 id; char p2[44]; bool a, b, c, e; };
extern "C" { static void __attribute__((noinline)) stub_006e61a8(S* p0, Mm* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { static void __attribute__((noinline)) stub_006e6974(S* p0, Mm* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" { static void __attribute__((noinline)) stub_006e6120(S* p0, Mm* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void fn_0004dfc8(Mm*, void*, u32, int, int);
extern "C" int fn_006e7110(S* s, int, int, Mm* m, void* p) { void* h = m->h; s->a = 1; if (s->b) { stub_006e61a8(s, m, p); stub_006e6974(s, m); stub_006e6120(s, m); fn_0004dfc8(m, h, s->id, 1, 0); } if (s->e || s->d->k != 7) return 1; return 3; }
